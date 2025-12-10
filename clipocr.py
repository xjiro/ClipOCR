"""
OCR Clipboard Image to Text
Reads an image from the clipboard, performs OCR using Tesseract, and copies the text to clipboard.
"""

from PIL import ImageGrab, Image
import pytesseract
import pyperclip
import sys

def ocr_clipboard():
    """
    Get image from clipboard, perform OCR, and put text back in clipboard.
    """
    try:
        # Get image from clipboard
        image = ImageGrab.grabclipboard()
        
        if image is None:
            print("Error: No image found in clipboard")
            return False
        
        if not isinstance(image, Image.Image):
            print("Error: Clipboard content is not an image")
            return False
        
        print("Image captured from clipboard")
        print(f"Image size: {image.size}")
        
        # Perform OCR using Tesseract
        print("Performing OCR...")
        text = pytesseract.image_to_string(image)
        
        if not text.strip():
            print("Warning: No text detected in image")
            return False
        
        # Copy text to clipboard
        pyperclip.copy(text)
        print("Text copied to clipboard successfully!")
        print(f"\nExtracted text:\n{'-'*50}")
        print(text)
        print('-'*50)
        
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    success = ocr_clipboard()
    sys.exit(0 if success else 1)
