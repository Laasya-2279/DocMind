from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os

VECTOR_STORE_PATH = "vector_store/faiss_index"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_or_update_vector_store(chunks: list[str]):
    if os.path.exists(VECTOR_STORE_PATH):
        db = FAISS.load_local(
            VECTOR_STORE_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )
        db.add_texts(chunks)
    else:
        db = FAISS.from_texts(chunks, embeddings)

    db.save_local(VECTOR_STORE_PATH)
