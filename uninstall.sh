#!/bin/bash

echo "Uninstalling Screenshot Debug Toggle..."

# Unload LaunchAgent
PLIST_PATH="$HOME/Library/LaunchAgents/com.screenshot.toggle.plist"
if [ -f "$PLIST_PATH" ]; then
    echo "Stopping and removing LaunchAgent..."
    launchctl unload "$PLIST_PATH" 2>/dev/null || true
    rm "$PLIST_PATH"
fi

# Remove the script
INSTALL_DIR="$HOME/.local/bin"
if [ -f "$INSTALL_DIR/screenshot_toggle.py" ]; then
    echo "Removing script..."
    rm "$INSTALL_DIR/screenshot_toggle.py"
fi

# Reset screenshot location to default (Desktop)
echo "Resetting screenshot location to Desktop..."
defaults write com.apple.screencapture location "$HOME/Desktop"
killall SystemUIServer 2>/dev/null || true

echo ""
echo "Uninstallation complete!"
echo ""
echo "Note: Your debug screenshots in ~/work/debug/shots/ have been preserved."
echo "You can delete them manually if desired."
