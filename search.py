import chromadb
from sentence_transformers import SentenceTransformer


# Connect to our local ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

# Get our electronics collection
collection = client.get_collection(name="electronics")

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# User's question
question = "What is a MOSFET?"

# Convert question into an embedding
question_embedding = model.encode(question).tolist()


# Search ChromaDB
results = collection.query(
    query_embeddings=[question_embedding],
    n_results=2
)


print("\n--- MOST RELEVANT CHUNKS ---\n")

for i, document in enumerate(results["documents"][0]):
    print(f"CHUNK {i + 1}")
    print(document)
    print("\n" + "-" * 60)