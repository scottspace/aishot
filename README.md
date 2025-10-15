# AIShot

A macOS menu bar app that makes working with AI assistants easier by automatically managing screenshot locations and copying paths to your clipboard.

![Menu Bar Icon](https://img.shields.io/badge/macOS-Menu%20Bar%20App-blue)

## Features

- **Visual Mode Indicator**: Menu bar icon shows current mode at a glance
  - ⚪ Gray Circle = Normal mode (screenshots save to Desktop)
  - 🟢 Green Circle = AI mode (screenshots save to ~/.aishot/)

- **One-Click Toggle**: Switch between modes with a single click

- **Auto-Copy to Clipboard**: In AI mode, screenshot paths are automatically copied to clipboard with quotes, making it easy to share with AI assistants like Claude

- **Auto-Start**: Launches automatically on login

- **Clean Filenames**: Automatically removes hidden file prefixes from screenshots

## Requirements

- macOS 10.12 or later
- Python 3.7 or later

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/aishot.git
   cd aishot
   ```

2. Run the install script:
   ```bash
   ./install.sh
   ```

That's it! The app will start automatically and appear in your menu bar.

## Usage

### Switching Modes

1. Click the circle icon in your menu bar
2. Select "Toggle"
3. The icon will change color to indicate the current mode

### Taking AI Screenshots

1. Switch to AI mode (icon turns green 🟢)
2. Take a screenshot using:
   - `Cmd + Shift + 3` (full screen)
   - `Cmd + Shift + 4` (selection)
   - `Cmd + Shift + 5` (screenshot utility)
3. The screenshot path is automatically copied to your clipboard
4. Paste anywhere with `Cmd + V`

### Example Workflow

Perfect for sharing screenshots with AI assistants like Claude:

```
You: Here's the error I'm seeing: "/Users/yourname/.aishot/Screenshot 2025-10-14 at 9.30.21 PM.png"
```

The AI can then read and analyze your screenshot directly!

## File Locations

- **Normal Mode**: Screenshots save to `~/Desktop` (macOS default)
- **AI Mode**: Screenshots save to `~/.aishot/`
- **Logs**: `~/.aishot/aishot.log` and `aishot.error.log`

## Uninstallation

```bash
./uninstall.sh
```

This will:
- Stop and remove the LaunchAgent
- Remove the app script
- Reset screenshot location to Desktop
- Preserve your screenshots (you can delete them manually if desired)

## How It Works

The app uses:
- **rumps**: For creating the macOS menu bar interface
- **watchdog**: For monitoring the ~/.aishot/ folder for new screenshots
- **macOS Launch Agents**: For auto-starting on login

When in AI mode, the app:
1. Monitors `~/.aishot/` for new files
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
tail -f ~/.aishot/aishot.error.log
```

### Clipboard not updating

Ensure you're in AI mode (icon should be green 🟢) and taking screenshots after switching to AI mode.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Author

Created to streamline workflows with AI assistants.
