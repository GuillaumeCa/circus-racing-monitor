# Circus Racing Monitor

This is a monitor for Star Citizen races. It captures a portion of the screen, extracts the position using OCR when the game is running, and sends it to a tracking server.

## Requirements (dev)

- Python 3.8+
- uv (https://docs.astral.sh/uv/)

## Installation (dev)

1. Clone the repository
2. Copy `config.example.cfg` to `config.cfg` and fill in the values
3. Install Tesseract OCR to `C:\Program Files\Tesseract-OCR`
4. Install and start the app with: `uv run main.py`
