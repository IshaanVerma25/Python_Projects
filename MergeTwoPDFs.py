from pypdf import PdfReader
from pypdf import PdfWriter
import os

# reader = PdfReader(r"C:\Users\ishaa\OneDrive\Desktop\Apaar ID.pdf")
# page = reader.pages[0]
# print(page.extract_text())


merger = PdfWriter()
# os.remove("merged-pdf.pdf")
files = [file for file in os.listdir() if file.endswith(".pdf")]
for file in files : 
    from pathlib import Path

    print("Processing:", file)
    print("File size:", Path(file).stat().st_size, "bytes")
    merger.append(file)

merger.write("Combined-pdf.pdf")
print(os.path.abspath("Combined-pdf.pdf"))
merger.close()
