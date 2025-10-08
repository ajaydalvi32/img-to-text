import pytesseract as tess
tess.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
from PIL import Image 
import tkinter as tk
from tkinter import filedialog

print("Select the image you want to convert")

root = tk.Tk()
root.withdraw()

image_path = filedialog.askopenfilename()

if image_path:
    img = Image.open(image_path)
    text = tess.image_to_string(img)
    
    print("Extracted Text:")
    print("=" * 50)
    print(text)
    print("=" * 50)
    
   
    output_file = image_path + ".txt"
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(text)
    print(f"Text saved to: {output_file}")
else:
    print("No file selected!")
