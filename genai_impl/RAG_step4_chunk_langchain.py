
# Goal: smart (recursive) chunking with LangChain's text splitter
# Install once:  pip install langchain-text-splitters pypdf

import re
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_path =  r"C:\Users\Krishna\Downloads\HR_Policy_Document.pdf"
reader = PdfReader(pdf_path)

def clean_text(text):
    text = re.sub(r"ABC Tech Pvt Ltd \| HR Leave Policy 2026 \| Internal Use Only", "", text)
    text = re.sub(r"Page \d+ of \d+", "", text)
    return text.strip()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,        # max characters in one chunk
    chunk_overlap=50,      # characters repeated from previous chunk
    separators=["\n\n", "\n", ". ", " ", ""],   # try paragraph, then line, sentence, word
)

all_chunks = []            # list of dicts: text + metadata
for page_number, page in enumerate(reader.pages, start=1):
    page_text = clean_text(page.extract_text())
    for piece in splitter.split_text(page_text):
        all_chunks.append({
            "id": f"hr-p{page_number}-c{len(all_chunks) + 1}",
            "text": piece,
            "metadata": {"source": pdf_path, "page": page_number},
        })

print("Total chunks:", len(all_chunks))
for chunk in all_chunks[:3]:
    print("\n", chunk["id"], chunk["metadata"])
    print(chunk["text"])
