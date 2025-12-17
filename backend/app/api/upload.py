from fastapi import APIRouter, UploadFile, File
import os

from app.utils.text_extractor import extract_text_from_pdf
from app.utils.chunker import chunk_text
from app.core.embeddings import create_or_update_vector_store

router = APIRouter()

UPLOAD_DIR = os.path.join("data", "uploaded_notes")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # 1️⃣ Save file
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # 2️⃣ Extract text
    text = extract_text_from_pdf(file_path)

    # 3️⃣ Chunk text
    chunks = chunk_text(text)

    # 4️⃣ Update vector store
    create_or_update_vector_store(chunks)

    return {
        "filename": file.filename,
        "chunks_added": len(chunks),
        "status": "uploaded and indexed"
    }
