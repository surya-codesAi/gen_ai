
# Goal: chunking FROM SCRATCH with plain Python (no library)

text = (
    "Every full-time employee gets 12 days of casual leave in a calendar year. "
    "Casual leave cannot be carried forward to the next year. "
    "Employees get 10 days of sick leave per year. "
    "A medical certificate is required if sick leave is more than 2 continuous days."
)

# ---------- Method 1: Fixed-size chunking with overlap ----------
def fixed_size_chunks(text, chunk_size=100, overlap=20):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        if end >= len(text):             # reached the end of the text -> stop
            break
        start = end - overlap            # step back a little -> overlap
    return chunks

print("=== Fixed-size (100 chars, 20 overlap) ===")
for i, c in enumerate(fixed_size_chunks(text), start=1):
    print(f"Chunk {i}: {c!r}")

# ---------- Method 2: Sentence-based chunking ----------
def sentence_chunks(text, sentences_per_chunk=2):
    sentences = [s.strip() + "." for s in text.split(".") if s.strip()]
    return [" ".join(sentences[i:i + sentences_per_chunk])
            for i in range(0, len(sentences), sentences_per_chunk)]

print("\n=== Sentence-based (2 sentences per chunk) ===")
for i, c in enumerate(sentence_chunks(text), start=1):
    print(f"Chunk {i}: {c}")
