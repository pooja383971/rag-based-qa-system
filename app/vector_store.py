import faiss
import os
import numpy as np

INDEX_PATH = "data/faiss_index/index.faiss"
DIMENSION = 384

index = faiss.IndexFlatL2(DIMENSION)
stored_chunks = []

def store_embeddings(chunks, embeddings):
    global index, stored_chunks

    embeddings = np.array(embeddings).astype("float32")
    index.add(embeddings)
    stored_chunks.extend(chunks)

    os.makedirs("data/faiss_index", exist_ok=True)
    faiss.write_index(index, INDEX_PATH)

def query_vector_store(query, k=3):
    if index.ntotal == 0:
        return []

    from app.embedding import model
    query_embedding = model.encode([query]).astype("float32")
    distances, indices = index.search(query_embedding, k)

    return [stored_chunks[i] for i in indices[0]]
