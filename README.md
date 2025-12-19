# Movier - Media Player Application

## Overview

Movier is a desktop media player application built with Python and PySide6 (Qt for Python). It provides a clean, modern graphical interface for playing video files with various controls including playback, volume adjustment, fullscreen mode, and looping functionality. The application leverages Qt's multimedia components for robust video playback and offers support for multiple video formats.

## Features

- **Video Playback**: Play, pause, restart, and rewind controls
- **Seeking**: Progress slider to jump to different positions in the video
- **Volume Control**: Adjustable volume slider
- **Fullscreen Mode**: Toggle between windowed and fullscreen viewing
- **Loop Playback**: Option to continuously repeat the video
- **File Opening**: Dialog for selecting video files from disk
- **Keyboard Shortcuts**: Press `Esc` to exit fullscreen mode
- **Supported Formats**: MP4, MKV, AVI, MOV, FLV, WMV

## Requirements

- Python 3.8 or higher
- PySide6 (Qt for Python)
- Qt Multimedia components

## Installation

1. Clone or download the project to your local machine
2. Install the required dependencies:
   ```bash
   pip install PySide6 PySide6-Addons PySide6-Essentials
   ```
3. Ensure you have Qt Multimedia components installed (usually included with PySide6)

## Usage

1. Run the application:
   ```bash
   python main.py
   ```
2. The player will start with the default intro.mp4 video
3. Use the menu or toolbar buttons to open a different video file
4. Control playback using the available buttons:
   - Play/Pause: Start or pause video playback
   - Restart: Restart the video from the beginning
   - Rewind: Skip back 10 seconds
   - Repeat: Toggle continuous loop playback
   - Fullscreen: Toggle fullscreen mode
   - Volume Slider: Adjust audio volume
   - Video Slider: Seek to different positions in the video

## Controls

| Button | Function |
|--------|----------|
| Start | Play the video |
| Stop | Pause the video |
| Restart | Restart the video from the beginning |
| Rewind | Skip back 10 seconds in the video |
| Repeat | Toggle continuous loop playback |
| Fullscreen | Toggle fullscreen mode |
| Advanced Settings | Show settings dialog |

## File Menu

- **Open**: Select and load a new video file from disk
- **Exit**: Close the application

## Technical Architecture

The application follows a modular design:

1. **UI Layer** (`player.ui`, `player_ui.py`): Handles the graphical interface elements created with Qt Designer
2. **Media Control Layer** (`media_player.py`): Manages video playback functionality extending QMediaPlayer
3. **Application Logic** (`main.py`): Coordinates UI and media controls in the MainWindow class

## Known Issues & Limitations

- The forward video functionality is marked as TODO and currently not implemented
- Frame-by-frame playback button exists but is not fully implemented
- Playlist functionality exists in UI but is not fully implemented
- Settings button opens a basic dialog but advanced settings are not implemented

## Project Structure

```
Movier/
├── main.py              # Main application entry point
├── media_player.py      # Custom MediaPlayer class
├── player_ui.py         # Auto-generated UI code
├── player.ui            # Qt Designer UI definition
├── intro.mp4            # Default video file
└── README.md            # This file
```

## Contributing

Contributions to improve Movier are welcome! Feel free to fork the repository, make improvements, and submit pull requests. Particularly needed improvements include:

- Implementing the forward video functionality
- Adding frame-by-frame playback
- Completing playlist functionality
- Implementing advanced settings
- Adding keyboard shortcuts for common functions

## Creating Executable

To create a standalone executable of Movier for distribution:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Install the project dependencies:
   ```bash
   pip install PySide6 PySide6-Addons PySide6-Essentials
   ```

3. Create the executable using the provided spec file:
   ```bash
   pyinstaller main.spec
   ```

   Or create a new spec file and build:
   ```bash
   pyi-makespec --onefile --windowed --name=Movier main.py
   pyinstaller Movier.spec
   ```

4. The executable will be created in the `dist/` folder as `Movier.exe`

## License

This project is open source and available under the MIT License (see LICENSE file for details).