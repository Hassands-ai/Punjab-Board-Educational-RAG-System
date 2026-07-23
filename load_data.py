"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
load_data.py

Purpose:
--------
1. Load all OCR TXT files.
2. Validate documents.
3. Create metadata.
4. Create LangChain Documents.
5. Display loading statistics.

Current Dataset:
---------------
- English Textbook
- Grammar
- StudyPlusPlus Chapters
- Freeilm Chapters

=========================================================
"""

import re

from pathlib import Path
from typing import List

from langchain_core.documents import Document


# =========================================================
# PROJECT ROOT
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent


# =========================================================
# DATASET PATHS
# =========================================================

DATASET_PATHS = {
    "Textbook": [
        PROJECT_ROOT / "Updated English 11 - OCR.txt",
    ],

    "Grammar": list(
        (PROJECT_ROOT / "Grammar").rglob("*.txt")
    ),

    "StudyPlusPlus": list(
        (PROJECT_ROOT / "studyplusplus Chapters").rglob("*.txt")
    ),

    "Freeilm": list(
        (PROJECT_ROOT / "freeilm Chapters").rglob("*.txt")
    ),
}


# =========================================================
# VALIDATE DOCUMENT
# =========================================================

def validate_document(text: str) -> bool:
    """
    Validate OCR text files.
    """

    if not text:
        return False

    text = text.strip()

    if len(text) == 0:
        return False

    if len(text) < 50:
        return False

    return True


# =========================================================
# GET CHAPTER NAME
# =========================================================

def get_chapter_name(
        source: str,
        file_name: str
) -> str:
    """
    Automatically generate chapter names.
    """

    # Official Textbook
    if source == "Textbook":
        return "Full Textbook"

    # Grammar Files
    if source == "Grammar":

        chapter_name = (
            file_name
            .replace(".txt", "")
            .replace("11th English", "")
            .strip()
        )

        return chapter_name

    # StudyPlusPlus & Freeilm
    if source in ["StudyPlusPlus", "Freeilm"]:

        numbers = re.findall(r"\d+", file_name)

        if numbers:

            lesson_number = numbers[-1]

            return (
                f"Lesson-"
                f"{lesson_number.zfill(2)}"
            )

        return "Unknown Chapter"

    return "Unknown"


# =========================================================
# CREATE METADATA
# =========================================================

def create_metadata(
        source: str,
        file_path: Path
) -> dict:
    """
    Create metadata for every document.
    """

    metadata = {

        "subject": "English",

        "source": source,

        "book_type": (
            "Official Textbook"
            if source == "Textbook"
            else "Guide Book"
        ),

        "chapter": get_chapter_name(
            source,
            file_path.name
        ),

        "filename": file_path.name,

        "filepath": str(file_path),

        "language": "English"

    }

    return metadata


# =========================================================
# LOAD DOCUMENTS
# =========================================================

def load_documents() -> List[Document]:
    """
    Load all TXT files and create LangChain documents.
    """

    documents = []

    total_files = 0
    skipped_files = 0

    print("\n" + "=" * 60)
    print("Punjab Board Educational RAG System")
    print("=" * 60)

    for source, file_paths in DATASET_PATHS.items():

        print(f"\nLoading {source} Files.....")

        for file_path in file_paths:

            total_files += 1

            try:

                text = file_path.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

                # Validate file
                if not validate_document(text):

                    print(
                        f"WARNING -> "
                        f"Skipped : "
                        f"{file_path.name}"
                    )

                    skipped_files += 1
                    continue

                # Create metadata
                metadata = create_metadata(
                    source,
                    file_path
                )

                # Create document
                document = Document(

                    page_content=text,

                    metadata=metadata

                )

                documents.append(document)

            except Exception as error:

                print(
                    f"ERROR -> "
                    f"{file_path.name}"
                )

                print(error)

                skipped_files += 1

    # =====================================================

    print("\n" + "=" * 60)

    print(
        f"Total Files Found      : "
        f"{total_files}"
    )

    print(
        f"Documents Created      : "
        f"{len(documents)}"
    )

    print(
        f"Skipped Files          : "
        f"{skipped_files}"
    )

    print("=" * 60)

    return documents


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    documents = load_documents()

    print("\nSUCCESS")

    print(
        f"Loaded {len(documents)} Documents."
    )

    # Display sample metadata
    if documents:

        print("\nSample Metadata:\n")

        print(
            documents[0].metadata
        )