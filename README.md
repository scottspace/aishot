# Screenshot Debug Toggle

A macOS menu bar app that makes debugging workflows easier by automatically managing screenshot locations and copying paths to your clipboard.

![Menu Bar Icon](https://img.shields.io/badge/macOS-Menu%20Bar%20App-blue)

## Features

- **Visual Mode Indicator**: Menu bar icon shows current mode at a glance
  - ⚪ Gray Circle = Normal mode (screenshots save to Desktop)
  - 🟢 Green Circle = Debug mode (screenshots save to ~/work/debug/shots/)

- **One-Click Toggle**: Switch between modes with a single click

- **Auto-Copy to Clipboard**: In debug mode, screenshot paths are automatically copied to clipboard with quotes, making it easy to share with AI assistants or paste into documentation

- **Auto-Start**: Launches automatically on login

- **Clean Filenames**: Automatically removes hidden file prefixes from screenshots

## Requirements

- macOS 10.12 or later
- Python 3.7 or later

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/screenshot-debug-toggle.git
   cd screenshot-debug-toggle
   ```

2. Run the install script:
   ```bash
   ./install.sh
   ```

That's it! The app will start automatically and appear in your menu bar.

## Usage

### Switching Modes

1. Click the circle icon in your menu bar
2. Select "Toggle" (or the appropriate option)
3. The icon will change color to indicate the current mode

### Taking Debug Screenshots

1. Switch to debug mode (icon turns green 🟢)
2. Take a screenshot using:
   - `Cmd + Shift + 3` (full screen)
   - `Cmd + Shift + 4` (selection)
   - `Cmd + Shift + 5` (screenshot utility)
3. The screenshot path is automatically copied to your clipboard
4. Paste anywhere with `Cmd + V`

### Example Workflow

Perfect for sharing screenshots with AI assistants like Claude:

```
You: Here's the error I'm seeing: "/Users/yourname/work/debug/shots/Screenshot 2025-10-14 at 9.30.21 PM.png"
```

The AI can then read and analyze your screenshot directly!

## File Locations

- **Normal Mode**: Screenshots save to `~/Desktop` (macOS default)
- **Debug Mode**: Screenshots save to `~/work/debug/shots/`
- **Logs**: `~/work/debug/screenshot_toggle.log` and `screenshot_toggle.error.log`

## Uninstallation

```bash
./uninstall.sh
```

This will:
- Stop and remove the LaunchAgent
- Remove the app script
- Reset screenshot location to Desktop
- Preserve your debug screenshots (you can delete them manually if desired)

## How It Works

The app uses:
- **rumps**: For creating the macOS menu bar interface
- **watchdog**: For monitoring the debug folder for new screenshots
- **macOS Launch Agents**: For auto-starting on login

When in debug mode, the app:
1. Monitors `~/work/debug/shots/` for new files
2. Removes hidden file prefixes (if any)
3. Copies the clean file path (with quotes) to your clipboard

## Troubleshooting

### App not appearing in menu bar

Check if the LaunchAgent is running:
```bash
launchctl list | grep screenshot
```

If not running, reload it:
```bash
launchctl load ~/Library/LaunchAgents/com.screenshot.toggle.plist
```

### Screenshots not being detected

Check the error log:
```bash
tail -f ~/work/debug/screenshot_toggle.error.log
```

### Clipboard not updating

Ensure you're in debug mode (icon should be green 🟢) and taking screenshots in the monitored directory.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Author

Created to streamline debugging workflows with AI assistants.
