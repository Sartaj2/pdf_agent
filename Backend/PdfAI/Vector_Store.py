from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

PERSIST_DIR = str((Path(__file__).resolve().parent / "chroma_db").resolve())
COLLECTION_NAME = "pdf_agent"
EMBEDDING_MODEL = "models/gemini-embedding-001"

# Cached singleton — reused across requests to save RAM and time
_db: Chroma | None = None


def _get_embeddings() -> GoogleGenerativeAIEmbeddings:
    return GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)


def _get_db(
    persist_directory: str = PERSIST_DIR,
    collection_name: str = COLLECTION_NAME,
) -> Chroma:
    global _db
    if _db is None:
        _db = Chroma(
            persist_directory=persist_directory,
            embedding_function=_get_embeddings(),
            collection_name=collection_name,
        )
    return _db


def ingest(
    pdf_path: str,
    persist_directory: str = PERSIST_DIR,
    collection_name: str = COLLECTION_NAME,
    reset: bool = True,
):
    global _db
    loader = PyPDFLoader(pdf_path)
    pages = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = splitter.split_documents(pages)

    embeddings = _get_embeddings()
    db = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings,
        collection_name=collection_name,
    )

    if reset:
        try:
            db.delete_collection()
        except Exception:
            pass
        db = Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings,
            collection_name=collection_name,
        )

    db.add_documents(chunks)
    db.persist()
    # Update the cached singleton with the freshly ingested db
    _db = db
    return db


def search(
    question: str,
    persist_directory: str = PERSIST_DIR,
    collection_name: str = COLLECTION_NAME,
):
    db = _get_db(persist_directory, collection_name)
    return db.similarity_search(question, k=3)

