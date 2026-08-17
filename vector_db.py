import chromadb
from sentence_transformers import SentenceTransformer
import pymupdf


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


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Create embeddings
embeddings = model.encode(chunks)


# Create local ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")


# Delete old collection
try:
    client.delete_collection(name="electronics")
except:
    pass


# Create fresh collection
collection = client.create_collection(
    name="electronics"
)


# Create metadata for each chunk
metadatas = [
    {
        "source": "electronics.pdf",
        "chunk": i + 1
    }
    for i in range(len(chunks))
]


# Store chunks, embeddings and metadata
collection.add(
    ids=[str(i) for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings.tolist(),
    metadatas=metadatas
)


print("Vector database created!")
print("Documents stored:", collection.count())