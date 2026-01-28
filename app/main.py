from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

# Create FastAPI app
app = FastAPI(
    title="RAG Based QA System",
    description="Upload documents and ask questions",
    version="1.0"
)

# ------------------------
# Health check route
# ------------------------
@app.get("/")
def read_root():
    return {"status": "API is running successfully"}

# ------------------------
# Upload document route
# ------------------------
@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "message": "File uploaded successfully (processing logic can be added)"
    }

# ------------------------
# Ask question route
# ------------------------
@app.post("/ask")
async def ask_question(question: str):
    return {
        "question": question,
        "answer": "This is a placeholder answer from the RAG system"
    }

# ------------------------
# IMPORTANT: Windows-safe entry point
# ------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=False  # VERY IMPORTANT for Windows
    )
