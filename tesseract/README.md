# Bundled Tesseract Runtime

This folder is used to bundle the Tesseract OCR runtime into the packaged executable.

## How to populate this folder

1. Download a Windows build of Tesseract OCR (for example from:
   https://github.com/UB-Mannheim/tesseract/releases)
2. Extract the contents of the archive so that `tesseract.exe` is at the root of this folder.
3. Ensure the `tessdata/` directory is also present in this folder.

When building with `python build.py`, the bundled Tesseract runtime will be included in
`dist/circus-racing-monitor/` and the packaged application will use it automatically.
