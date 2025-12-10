# ClipOCR

A simple Python script that extracts text from clipboard images using Tesseract OCR and copies the text back to your clipboard.

## Requirements

- Python 3.6+
- Tesseract OCR installed on your system

## Installation

1. Install Tesseract OCR:
   - **Windows**: Download from [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
   - **macOS**: `brew install tesseract`
   - **Linux**: `sudo apt install tesseract-ocr`

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Copy an image to your clipboard (screenshot, copy image from browser, etc.)
2. Run the script:
```bash
python clipocr.py
```
3. The extracted text will be copied to your clipboard

## License

MIT License - see [LICENSE](LICENSE) file for details
