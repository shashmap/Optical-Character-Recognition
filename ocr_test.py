import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = cv2.imread(r"C:\Users\shash\OneDrive\Pictures\Screenshots\Screenshot 2026-12-01 213834.png")

if img is None:
    print("Image not found!")
else:
    
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # Convert BGR to RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    
    text = pytesseract.image_to_string(img, config="--psm 3")

    print("Extracted Text:")
    print(text)