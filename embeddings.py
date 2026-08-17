import pymupdf
from sentence_transformers import SentenceTransformer


# Load PDF
pdf = pymupdf.open("electronics.pdf")

full_text = ""

for page in pdf:
    full_text += page.get_text()


# Create chunks
chunk_size = 2000
overlap = 300

chunks = []

start = 0

while start < len(full_text):
    end = start + chunk_size

    chunk = full_text[start:end]
    chunks.append(chunk)

    start = end - overlap


print("Total chunks:", len(chunks))


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Create embeddings for all chunks
embeddings = model.encode(chunks)


print("Embeddings created!")
print("Number of embeddings:", len(embeddings))
print("Vector length:", len(embeddings[0]))