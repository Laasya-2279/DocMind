from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

FAISS_INDEX_PATH = "vector_store/faiss_index"


def get_retriever(k: int = 4):
    """
    Load FAISS vector store and return a retriever.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.load_local(
        FAISS_INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store.as_retriever(search_kwargs={"k": k})


def retrieve_documents(query: str, k: int = 4):
    """
    Retrieve top-k relevant documents for a given query.
    """
    retriever = get_retriever(k)
    docs = retriever.invoke(query)
    return docs
