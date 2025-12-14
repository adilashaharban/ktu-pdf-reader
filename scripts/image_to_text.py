import os
from PIL import Image
import pytesseract

# -------------------------------
# 1️⃣ Set up base directories
# -------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMAGE_ROOT = os.path.join(BASE_DIR, "output", "images")
TEXT_ROOT = os.path.join(BASE_DIR, "output", "text")
os.makedirs(TEXT_ROOT, exist_ok=True)

# -------------------------------
# 2️⃣ Loop through PDF image folders
# -------------------------------
if not os.path.exists(IMAGE_ROOT):
    print(f"❌ Image folder not found: {IMAGE_ROOT}")
    exit()

pdf_folders = [f for f in os.listdir(IMAGE_ROOT) if os.path.isdir(os.path.join(IMAGE_ROOT, f))]

if not pdf_folders:
    print("❌ No image folders found in output/images/")
    exit()

for pdf_folder in pdf_folders:
    pdf_folder_path = os.path.join(IMAGE_ROOT, pdf_folder)
    text_output_path = os.path.join(TEXT_ROOT, f"{pdf_folder}.txt")

    all_text = ""

    # Sort images to preserve page order
    image_files = sorted([f for f in os.listdir(pdf_folder_path) if f.lower().endswith(".png")])
    if not image_files:
        print(f"⚠️ No images found in {pdf_folder_path}, skipping...")
        continue

    for img_file in image_files:
        img_path = os.path.join(pdf_folder_path, img_file)
        try:
            text = pytesseract.image_to_string(Image.open(img_path))
            all_text += text + "\n\n"
        except Exception as e:
            print(f"⚠️ Error reading {img_path}: {e}")

    # Save text to file
    with open(text_output_path, "w", encoding="utf-8") as f:
        f.write(all_text)

    print(f"✅ Saved text for {pdf_folder} → {text_output_path}")

print("🎉 OCR complete for all PDFs!")
