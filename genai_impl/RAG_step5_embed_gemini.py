
# Goal: turn text into numbers (embeddings) with Gemini, then compare meaning with numpy
# Install once:  pip install google-genai python-dotenv numpy
# .env file (same folder):  GEMINI_API_KEY=your_key_here

import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()                      # reads GEMINI_API_KEY from .env
client = genai.Client()            # picks up the key automatically

EMBED_MODEL = "gemini-embedding-001"  # embedding model for text -> vector
# EMBED_MODEL = "gemini-embedding-2"  # embedding model for text -> vector

def embed(texts, task_type):
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=texts,
        # contents = [types.Content(parts=[types.Part.from_text(text=t)]) for t in texts],  # one bag per text
        config=types.EmbedContentConfig(task_type=task_type,output_dimensionality=768),
    )
    return [np.array(e.values) for e in result.embeddings]

def cosine_similarity(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

chunks = [
    "Employees get 10 days of sick leave per year.",
    "Employees can work from home for up to 2 days per week with manager approval.",
    "Confirmed employees must serve a notice period of 60 days.",
]
question = "How many days can I stay home when I have fever?"

chunk_vectors = embed(chunks, "RETRIEVAL_DOCUMENT")
question_vector = embed([question], "RETRIEVAL_QUERY")[0]

print(question_vector.shape)

print("Vector length:", len(question_vector))

print("First 5 numbers:", np.round(question_vector[:5], 3))
print()
for text, vec in zip(chunks, chunk_vectors):
    print(f"{cosine_similarity(question_vector, vec):.3f}  ->  {text}")
