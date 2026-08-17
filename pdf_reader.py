import pymupdf

pdf = pymupdf.open("electronics.pdf")

full_text = ""

for page in pdf:
    full_text += page.get_text()

print("Total characters:", len(full_text))


# Chunk settings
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

print("\n--- FIRST CHUNK ---")
print(chunks[0])