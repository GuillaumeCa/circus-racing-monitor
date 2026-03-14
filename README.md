# Circus Racing Monitor

This is a monitor for Star Citizen races. It captures a portion of the screen, extracts the position using OCR when the game is running, and sends it to a tracking server.

## Requirements (dev)

- Python 3.8+
- uv (https://docs.astral.sh/uv/)

## Running in development mode

1. Clone the repository
2. Copy `config.example.cfg` to `config.cfg` and fill in the values
3. Install Tesseract OCR (either system-wide or see the "Building a standalone executable" section below)
4. Start the app:
   ```bash
   uv run main.py
   ```

## Building a standalone executable (Windows)

This project can be packaged into a single executable using PyInstaller, including a bundled
Tesseract runtime.

2. Populate the `tesseract/` folder with a Windows Tesseract OCR runtime.
   - Download a build from https://github.com/UB-Mannheim/tesseract/releases
   - Extract so that `tesseract.exe` is in `tesseract/` and the `tessdata/` folder is present.
3. Build the executable:
   ```bash
   uv run build.py
   ```
4. Run the packaged app:
   ```bash
   dist/circus-racing-monitor/circus-racing-monitor.exe
   ```

> Note: If `tesseract/` is not provided, the packaged executable will attempt to use a system
> installation of Tesseract (on PATH).
