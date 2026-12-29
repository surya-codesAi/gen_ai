
# Goal: clean the raw text (remove header, footer, page numbers, extra spaces)
# Uses only `re`, which you already learnt in the Python course.

import re
from pypdf import PdfReader

pdf_path =  r"C:\Users\Krishna\Downloads\HR_Policy_Document.pdf"
reader = PdfReader(pdf_path)

def clean_text(text):
    text = re.sub(r"ABC Tech Pvt Ltd \| HR Leave Policy 2026 \| Internal Use Only", "", text)  # header
    text = re.sub(r"Page \d+ of \d+", "", text)       # footer like "Page 2 of 3"
    text = re.sub(r"[ \t]+", " ", text)               # many spaces -> one space
    text = re.sub(r"\n{2,}", "\n", text)              # many blank lines -> one
    return text.strip()

pages = []
for page_number, page in enumerate(reader.pages, start=1):
    pages.append({
        "text": clean_text(page.extract_text()),
        "metadata": {"source": pdf_path, "page": page_number, "department": "HR"},
    })

print("----- Page 1 (clean) -----")
print(pages[1]["text"])
print("Metadata:", pages[1]["metadata"])
