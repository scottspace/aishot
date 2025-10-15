#!/usr/bin/env python3
"""
Screenshot Debug Mode Toggle
A macOS menu bar app to toggle screenshot save location between debug and normal modes.
"""

import rumps
import subprocess
import os
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time


class ScreenshotHandler(FileSystemEventHandler):
    """Handles new screenshot file events."""

    def __init__(self, debug_path):
        self.debug_path = debug_path
        self.last_file = None
        self.last_time = 0

    def _process_screenshot(self, file_path):
        """Process a screenshot file - rename if needed and copy to clipboard."""
        # Avoid duplicate events
        current_time = time.time()
        if file_path == self.last_file and (current_time - self.last_time) < 2:
            return

        self.last_file = file_path
        self.last_time = current_time

        path_obj = Path(file_path)
        filename = path_obj.name
        final_path = file_path

        # If filename starts with a dot, remove it
        if filename.startswith('.') and filename != '.':
            new_filename = filename[1:]
            new_path = path_obj.parent / new_filename

            try:
                os.rename(file_path, new_path)
                final_path = str(new_path)
                time.sleep(0.1)
            except Exception as e:
                print(f"Failed to rename file: {e}")
                return

        # Copy quoted path to clipboard
        try:
            quoted_path = f'"{final_path}"'
            subprocess.run(['pbcopy'], input=quoted_path.encode(), check=True)
        except Exception as e:
            print(f"Failed to copy path to clipboard: {e}")

    def on_created(self, event):
        """Called when a new file is created."""
        if event.is_directory:
            return

        # Only process screenshot files (png by default on macOS)
        if event.src_path.endswith(('.png', '.jpg', '.jpeg')):
            self._process_screenshot(event.src_path)

    def on_modified(self, event):
        """Called when a file is modified - macOS might use this for screenshots."""
        if event.is_directory:
            return

        # Only process screenshot files (png by default on macOS)
        if event.src_path.endswith(('.png', '.jpg', '.jpeg')):
            # Check if file exists and has size (fully written)
            try:
                if os.path.exists(event.src_path) and os.path.getsize(event.src_path) > 0:
                    self._process_screenshot(event.src_path)
            except Exception:
                pass


class ScreenshotToggle(rumps.App):
    def __init__(self):
        super(ScreenshotToggle, self).__init__("⚪", quit_button=None)

        # Define paths
        self.debug_path = str(Path.home() / ".aishot")
        self.default_path = str(Path.home() / "Desktop")

        # Ensure debug directory exists
        os.makedirs(self.debug_path, exist_ok=True)

        # Set up file observer
        self.observer = None
        self.event_handler = ScreenshotHandler(self.debug_path)

        # Check current state and set initial icon
        self.update_state()
        self.update_observer()

        # Set up menu items - minimal menu with toggle at top
        self.menu = [
            rumps.MenuItem("Toggle", callback=self.toggle_mode),
        ]

        self.update_menu_status()

    def get_current_location(self):
        """Get the current screenshot save location."""
        try:
            result = subprocess.run(
                ["defaults", "read", "com.apple.screencapture", "location"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                # If no custom location is set, it defaults to Desktop
                return self.default_path
        except Exception:
            return self.default_path

    def set_screenshot_location(self, path):
        """Set the screenshot save location."""
        try:
            subprocess.run(
                ["defaults", "write", "com.apple.screencapture", "location", path],
                check=True
            )
            # Restart SystemUIServer to apply changes
            subprocess.run(["killall", "SystemUIServer"])
            return True
        except Exception as e:
            rumps.alert("Error", f"Failed to change screenshot location: {e}")
            return False

    def update_state(self):
        """Update the menu bar icon based on current state."""
        current_location = self.get_current_location()

        if current_location == self.debug_path:
            # Debug mode - green circle
            self.title = "🟢"
            self.is_debug_mode = True
        else:
            # Normal mode - gray circle
            self.title = "⚪"
            self.is_debug_mode = False

    def update_observer(self):
        """Start or stop the file observer based on debug mode."""
        current_location = self.get_current_location()

        if current_location == self.debug_path:
            # Start observer if not already running
            if self.observer is None or not self.observer.is_alive():
                self.observer = Observer()
                self.observer.schedule(self.event_handler, self.debug_path, recursive=False)
                self.observer.start()
        else:
            # Stop observer if running
            if self.observer and self.observer.is_alive():
                self.observer.stop()
                self.observer.join()

    def update_menu_status(self):
        """Update the toggle menu item text based on current mode."""
        current_location = self.get_current_location()

        if current_location == self.debug_path:
            self.menu["Toggle"].title = "Switch to Normal"
        else:
            self.menu["Toggle"].title = "Switch to Debug"

    def toggle_mode(self, _=None):
        """Toggle between debug and normal mode."""
        current_location = self.get_current_location()

        if current_location == self.debug_path:
            # Switch to normal mode
            self.set_screenshot_location(self.default_path)
        else:
            # Switch to debug mode
            self.set_screenshot_location(self.debug_path)

        # Update icon, menu, and observer
        self.update_state()
        self.update_menu_status()
        self.update_observer()


if __name__ == "__main__":
    app = ScreenshotToggle()
    app.run()
