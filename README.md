# 📄 KTU PDF Reader – PDF to Text OCR Pipeline

A Python-based tool to convert **KTU study PDFs** into **images and searchable text** using OCR.  
This is useful for note generation, syllabus-based QA systems, and RAG (Retrieval-Augmented Generation) pipelines.

---

## 🚀 Features

- Convert PDF files into high-quality images
- Extract text from images using Tesseract OCR
- Automatically process multiple PDFs
- Organized output structure (images + text)
- Windows-friendly setup

---

## 🧠 Tech Stack

- Python 3.13
- pdf2image
- Poppler (PDF rendering)
- Tesseract OCR
- Pillow
- OpenCV

---

## 📁 Project Structure

ktu-pdf-reader/
│
├── scripts/
│ ├── pdf_to_image.py # Convert PDFs → images
│ └── image_to_text.py # Convert images → text (OCR)
│
├── input/
│ └── pdfs/ # Place input PDFs here
│
├── output/
│ ├── images/ # Generated images
│ └── text/ # Extracted text files
│
├── requirements.txt
├── README.md
└── .gitignore

yaml
Copy code

---

## ⚙️ Setup Instructions (Windows)

### 1️⃣ Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ktu-pdf-reader.git
cd ktu-pdf-reader
2️⃣ Create & activate virtual environment
powershell
Copy code
python -m venv imgEnv
.\imgEnv\Scripts\Activate.ps1
3️⃣ Install Python dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Install Poppler
Download Poppler for Windows
👉 https://github.com/oschwartz10612/poppler-windows/releases

Extract it

Add poppler/Library/bin to System PATH

Verify:

bash
Copy code
pdftoppm -h
5️⃣ Install Tesseract OCR
Download installer from:
👉 https://github.com/UB-Mannheim/tesseract/wiki

Install it

Add the install path (e.g.):

makefile
Copy code
C:\Program Files\Tesseract-OCR
to System PATH

Verify:

bash
Copy code
tesseract --version
▶️ Usage
Convert PDFs to images
bash
Copy code
python scripts/pdf_to_image.py
Convert images to text (OCR)
bash
Copy code
python scripts/image_to_text.py
Extracted text files will be available in:

arduino
Copy code
output/text/
🎯 Use Cases
KTU exam preparation

Syllabus-based AI assistants

RAG pipelines

Digital notes creation

Searchable archives

📌 Notes
pip install tesseract installs only a Python wrapper — the OCR engine must be installed separately.

Output folders are ignored in git to keep the repository clean.

👩‍💻 Author
Adila Shaharban
BTech CSE, GCE Kannur
Interested in AI, ML, OCR, and educational technology.

📜 License
This project is open-source and free to use for educational purposes.

yaml
Copy code

---

## ✅ Final Check

Once pushed:
- Repo is **public**
- README renders nicely
- No virtual env or outputs uploaded

---

If you want next:
- ✔️ Improve README visuals
- ✔️ Add sample PDF
- ✔️ Add CLI arguments
- ✔️ Extend this into a **KTU RAG system**

Just tell me what you want to build next 🚀