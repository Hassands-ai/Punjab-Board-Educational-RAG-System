"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
text_cleaner.py

Purpose:
--------
1. Clean OCR extracted text.
2. Preserve metadata.
3. Remove unnecessary spaces.
4. Normalize text formatting.
5. Return clean documents.

=========================================================
"""

import re
from typing import List

from langchain_core.documents import Document

from load_data import load_documents


# =========================================================
# CLEAN TEXT
# =========================================================

def clean_text(text: str) -> str:
    """
    Clean OCR extracted text.
    """

    # Remove leading and trailing spaces
    text = text.strip()

    # Remove tabs
    text = text.replace("\t", " ")

    # Remove multiple spaces
    text = re.sub(r"[ ]+", " ", text)

    # Remove unnecessary blank lines
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    # Remove extra line spaces
    text = re.sub(r"\s+\n", "\n", text)

    return text


# =========================================================
# CLEAN DOCUMENTS
# =========================================================

def clean_documents(
        documents: List[Document]
) -> List[Document]:
    """
    Clean all loaded documents.
    """

    cleaned_documents = []

    for document in documents:

        cleaned_text = clean_text(
            document.page_content
        )

        cleaned_document = Document(

            page_content=cleaned_text,

            metadata=document.metadata

        )

        cleaned_documents.append(
            cleaned_document
        )

    return cleaned_documents


# =========================================================
# DISPLAY STATISTICS
# =========================================================

def display_statistics(
        original_documents: List[Document],
        cleaned_documents: List[Document]
) -> None:

    print("\n" + "=" * 60)
    print("Text Cleaning Completed")
    print("=" * 60)

    print(
        f"Original Documents : "
        f"{len(original_documents)}"
    )

    print(
        f"Clean Documents    : "
        f"{len(cleaned_documents)}"
    )

    print("=" * 60)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print("\nLoading Documents.....")

    documents = load_documents()

    print("\nCleaning Documents.....")

    cleaned_documents = clean_documents(
        documents
    )

    display_statistics(
        documents,
        cleaned_documents
    )

    if cleaned_documents:

        print("\nSample Metadata:\n")

        print(
            cleaned_documents[0].metadata
        )

        print("\nSample Text Preview:\n")

        print(
            cleaned_documents[0]
            .page_content[:500]
        )