"""
End-to-end RAG test script

This script verifies:
1. PDF text extraction
2. Chunking
3. Vector store creation
4. Retrieval
5. Gemini-based answer generation
"""

from app.utils.text_extractor import extract_text_from_pdf
from app.utils.chunker import chunk_text
from app.core.embeddings import create_vector_store
from app.core.retriever import retrieve_documents
from app.core.rag_pipeline import generate_answer


def main():
    # 🔹 Path to your uploaded PDF
    file_path = "../data/uploaded_notes/flat.pdf"

    print("\n📄 Step 1: Extracting text from PDF...")
    text = extract_text_from_pdf(file_path)
    print(f"✅ Extracted {len(text)} characters")

    print("\n✂️ Step 2: Chunking text...")
    chunks = chunk_text(text)
    print(f"✅ Created {len(chunks)} chunks")

    print("\n🧠 Step 3: Creating / updating vector store...")
    create_vector_store(chunks)
    print("✅ Vector store ready")

    print("\n🔍 Step 4: Testing retrieval only...")
    query = "What is a universal Turing machine?"
    retrieved_docs = retrieve_documents(query, k=3)

    for i, doc in enumerate(retrieved_docs, 1):
        print(f"\n--- Retrieved Chunk {i} ---")
        print(doc.page_content[:300])

    print("\n🤖 Step 5: Generating final RAG answer (Gemini)...")
    result = generate_answer(query)

    print("\n================ FINAL ANSWER ================\n")
    print(result["answer"])

    print("\n================ SOURCES =====================\n")
    for i, src in enumerate(result["sources"], 1):
        print(f"Source {i}:")
        print(src)
        print("-" * 40)


if __name__ == "__main__":
    main()
