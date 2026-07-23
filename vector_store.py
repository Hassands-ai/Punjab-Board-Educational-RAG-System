"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
vector_store.py

Purpose:
--------
1. Create ChromaDB.
2. Store chunked documents.
3. Persist vector database.
4. Load existing database.
5. Return vector store.

=========================================================
"""

from pathlib import Path

from langchain_chroma import Chroma

from chunking import (
    chunk_documents
)

from load_data import (
    load_documents
)

from text_cleaner import (
    clean_documents
)

from embeddings import (
    load_embedding_model
)


# =========================================================
# CONFIGURATION
# =========================================================

VECTOR_DB_PATH = "./vector_db"


# =========================================================
# CREATE VECTOR STORE
# =========================================================

def create_vector_store():

    """
    Create ChromaDB vector store.
    """

    print("\nLoading Documents.....")

    documents = load_documents()

    print("\nCleaning Documents.....")

    clean_docs = clean_documents(
        documents
    )

    print("\nCreating Chunks.....")

    chunks = chunk_documents(
        clean_docs
    )

    print("\nLoading Embedding Model.....")

    embedding_model = (
        load_embedding_model()
    )

    print("\nCreating ChromaDB.....")

    vector_store = Chroma.from_documents(

        documents=chunks,

        embedding=embedding_model,

        persist_directory=VECTOR_DB_PATH

    )

    return vector_store, chunks


# =========================================================
# LOAD VECTOR STORE
# =========================================================

def load_vector_store():

    """
    Load existing ChromaDB.
    """

    embedding_model = (
        load_embedding_model()
    )

    vector_store = Chroma(

        persist_directory=VECTOR_DB_PATH,

        embedding_function=embedding_model

    )

    return vector_store


# =========================================================
# DISPLAY INFORMATION
# =========================================================

def display_information(total_chunks):

    print("\n" + "=" * 60)

    print("Vector Database Created Successfully")

    print("=" * 60)

    print(
        f"Vector DB Path : "
        f"{VECTOR_DB_PATH}"
    )

    print(
        f"Chunks Stored  : "
        f"{total_chunks}"
    )

    print("=" * 60)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    vector_db, chunks = (
        create_vector_store()
    )

    display_information(

        total_chunks=len(chunks)

    )

    print("\nSUCCESS")

    print(
        "\nChromaDB is ready "
        "for Retrieval."
    )