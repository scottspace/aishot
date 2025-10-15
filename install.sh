#!/bin/bash
set -e

echo "Installing Screenshot Debug Toggle..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not installed."
    exit 1
fi

# Install required Python packages
echo "Installing Python dependencies..."
pip3 install rumps watchdog

# Create debug directory
DEBUG_DIR="$HOME/work/debug/shots"
echo "Creating debug directory at $DEBUG_DIR..."
mkdir -p "$DEBUG_DIR"

# Copy the script to a standard location
INSTALL_DIR="$HOME/.local/bin"
mkdir -p "$INSTALL_DIR"
cp screenshot_toggle.py "$INSTALL_DIR/screenshot_toggle.py"
chmod +x "$INSTALL_DIR/screenshot_toggle.py"

# Get the Python path
PYTHON_PATH=$(which python3)

# Create LaunchAgent plist
PLIST_PATH="$HOME/Library/LaunchAgents/com.screenshot.toggle.plist"
echo "Creating LaunchAgent at $PLIST_PATH..."

cat > "$PLIST_PATH" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.screenshot.toggle</string>

    <key>ProgramArguments</key>
    <array>
        <string>$PYTHON_PATH</string>
        <string>$INSTALL_DIR/screenshot_toggle.py</string>
    </array>

    <key>RunAtLoad</key>
    <true/>

    <key>KeepAlive</key>
    <false/>

    <key>StandardOutPath</key>
    <string>$DEBUG_DIR/../screenshot_toggle.log</string>

    <key>StandardErrorPath</key>
    <string>$DEBUG_DIR/../screenshot_toggle.error.log</string>
</dict>
</plist>
EOF

# Load the LaunchAgent
echo "Loading LaunchAgent..."
launchctl unload "$PLIST_PATH" 2>/dev/null || true
launchctl load "$PLIST_PATH"

echo ""
echo "Installation complete!"
echo ""
echo "The Screenshot Debug Toggle app is now running in your menu bar."
echo "Look for a gray circle (⚪) or green circle (🟢) icon."
echo ""
echo "Usage:"
echo "  - Click the icon and select 'Toggle' to switch between modes"
echo "  - Gray (⚪): Normal mode - screenshots go to ~/Desktop"
echo "  - Green (🟢): Debug mode - screenshots go to $DEBUG_DIR"
echo "  - In debug mode, screenshot paths are automatically copied to clipboard"
echo ""
echo "To uninstall:"
echo "  ./uninstall.sh"
