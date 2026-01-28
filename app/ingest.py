import fitz  # PyMuPDF
from app.chunking import chunk_text
from app.embedding import embed_chunks
from app.vector_store import store_embeddings

def read_pdf(file_bytes):
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def process_document(filename: str, file_bytes: bytes):
    if filename.endswith(".pdf"):
        text = read_pdf(file_bytes)
    else:
        text = file_bytes.decode("utf-8")

    chunks = chunk_text(text)
    embeddings = embed_chunks(chunks)
    store_embeddings(chunks, embeddings)

    print(f"[INFO] Indexed {len(chunks)} chunks")
