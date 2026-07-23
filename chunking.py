"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
chunking.py

Purpose:
--------
1. Chunk cleaned documents.
2. Preserve metadata.
3. Create unique chunk IDs.
4. Generate chunk statistics.
5. Return chunked documents.

=========================================================
"""

from typing import List

from langchain_core.documents import Document

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from load_data import load_documents
from text_cleaner import clean_documents


# =========================================================
# CONFIGURATION
# =========================================================

CHUNK_SIZE = 800

CHUNK_OVERLAP = 100


# =========================================================
# CREATE TEXT SPLITTER
# =========================================================

def create_text_splitter():

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=CHUNK_SIZE,

        chunk_overlap=CHUNK_OVERLAP,

        keep_separator=True,

        separators=[

            "\n\n",
            "\n",
            ". ",
            "? ",
            "! ",
            " ",
            ""

        ]

    )

    return splitter


# =========================================================
# CHUNK DOCUMENTS
# =========================================================

def chunk_documents(
        documents: List[Document]
) -> List[Document]:

    """
    Create chunks while preserving metadata.
    """

    splitter = create_text_splitter()

    chunks = []

    chunk_counter = 1

    for document in documents:

        document_chunks = (

            splitter.split_documents(
                [document]
            )

        )

        total_chunks = len(
            document_chunks
        )

        for chunk in document_chunks:

            # preserve metadata
            metadata = dict(
                chunk.metadata
            )

            metadata["chunk_id"] = (
                chunk_counter
            )

            metadata["total_chunks"] = (
                total_chunks
            )

            metadata["chunk_size"] = (
                CHUNK_SIZE
            )

            metadata["chunk_overlap"] = (
                CHUNK_OVERLAP
            )

            chunk.metadata = metadata

            chunks.append(
                chunk
            )

            chunk_counter += 1

    return chunks


# =========================================================
# DISPLAY STATISTICS
# =========================================================

def display_statistics(

        total_documents,

        total_chunks

):

    print("\n" + "="*60)

    print(
        "Chunking Completed"
    )

    print("="*60)

    print(

        f"Original Documents : "
        f"{total_documents}"

    )

    print(

        f"Chunks Created     : "
        f"{total_chunks}"

    )

    print(

        f"Chunk Size         : "
        f"{CHUNK_SIZE}"

    )

    print(

        f"Chunk Overlap      : "
        f"{CHUNK_OVERLAP}"

    )

    print("="*60)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print(
        "\nLoading Documents....."
    )

    documents = load_documents()


    print(
        "\nCleaning Documents....."
    )

    clean_docs = clean_documents(
        documents
    )


    print(
        "\nCreating Chunks....."
    )

    chunks = chunk_documents(
        clean_docs
    )


    display_statistics(

        total_documents=len(
            clean_docs
        ),

        total_chunks=len(
            chunks
        )

    )


    if chunks:

        print(
            "\nSample Chunk Metadata:\n"
        )

        print(

            chunks[0].metadata

        )


        print(
            "\nSample Chunk Preview:\n"
        )

        print(

            chunks[0]
            .page_content[:700]

        )