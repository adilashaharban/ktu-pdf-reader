import os
from pdf2image import convert_from_path

# Absolute base directory (project root)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

INPUT_DIR = os.path.join(BASE_DIR, "input", "pdfs")
OUTPUT_DIR = os.path.join(BASE_DIR, "output", "images")

os.makedirs(OUTPUT_DIR, exist_ok=True)

pdf_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(".pdf")]

if not pdf_files:
    print("❌ No PDF files found in input/pdfs")
    exit()

for pdf_file in pdf_files:
    pdf_path = os.path.join(INPUT_DIR, pdf_file)
    print(f"📄 Processing: {pdf_file}")

    images = convert_from_path(pdf_path)

    pdf_name = os.path.splitext(pdf_file)[0]
    pdf_output_dir = os.path.join(OUTPUT_DIR, pdf_name)
    os.makedirs(pdf_output_dir, exist_ok=True)

    for i, img in enumerate(images):
        img_path = os.path.join(pdf_output_dir, f"page_{i+1}.png")
        img.save(img_path, "PNG")

    print(f"✅ Saved images to {pdf_output_dir}")
