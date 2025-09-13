import os
from PyPDF2 import PdfMerger

def merge_pdfs_in_folder(folder_path, output_filename="merged.pdf"):
    # Get only .pdf files, sorted by filename
    pdf_files = sorted([f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")])

    if not pdf_files:
        print("No PDF files found in the folder.")
        return

    merger = PdfMerger()

    for pdf in pdf_files:
        pdf_path = os.path.join(folder_path, pdf)
        print(f"Adding: {pdf_path}")
        merger.append(pdf_path)

    output_path = os.path.join(folder_path, output_filename)
    merger.write(output_path)
    merger.close()

    print(f"✅ Merged PDF saved as: {output_path}")

if __name__ == "__main__":
    # Example usage:
    folder = r"D:\pdfs"  # change to your folder
    merge_pdfs_in_folder(folder, "combined.pdf")
