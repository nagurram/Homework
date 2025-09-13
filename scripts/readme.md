

# PDF Merger

A simple Python script to merge all PDF files in a folder into a single document using [PyPDF2](https://pypi.org/project/PyPDF2/).

---

## 📦 Requirements

- Python 3.7+
- PyPDF2

Install PyPDF2 with:

```sh
pip install PyPDF2
```

---

## 🚀 Usage

1. Place all the PDF files you want to merge in a single folder.
2. Edit the `folder` variable in `PdfMergermain.py` to point to your folder (e.g., `folder = r"D:\pdfs"`).
3. Optionally, change the output filename (default is `merged.pdf`).
4. Run the script:

```sh
python PdfMergermain.py
```

All PDF files in the specified folder will be merged (in filename order) into a single PDF.

---

## ⚙️ Notes

- Only files with a `.pdf` extension (case-insensitive) are merged.
- The merged PDF will be saved in the same folder as the input files.
- The order of files in the merged PDF is determined by filename sorting.
- Works offline — no internet connection required.
- Tested with PyPDF2 v3.x.