# Goal: read a PDF and get its text, page by page (Document Ingestion + Text Extraction)
# Install once (inside the course venv):  pip install pypdf

from pypdf import PdfReader

pdf_path =r"C:\Users\Krishna\Downloads\HR_Policy_Document.pdf"

reader = PdfReader(pdf_path)

print("Total pages:", len(reader.pages))

pages = []                                   # list of dicts -> one dict per page
for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()               # pull plain text out of the page
    pages.append({"page": page_number, "source": pdf_path, "text": text})

# Look at page 1 exactly as pypdf gives it (header + footer included)
print("----- Page 1 (raw) -----")
print(pages[0]["text"])
