import fitz  # PyMuPDF

doc = fitz.open("example.pdf")
for page in doc:
    print(page.get_text())