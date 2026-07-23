"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
embeddings.py

Purpose:
--------
1. Load embedding model.
2. Generate embeddings.
3. Validate model loading.
4. Return embedding model.

=========================================================
"""

from langchain_huggingface import (
    HuggingFaceEmbeddings
)


# =========================================================
# CONFIGURATION
# =========================================================

EMBEDDING_MODEL = (
    "BAAI/bge-small-en-v1.5"
)


# =========================================================
# LOAD EMBEDDING MODEL
# =========================================================

def load_embedding_model():
    """
    Load HuggingFace embedding model.
    """

    embedding_model = HuggingFaceEmbeddings(

        model_name=EMBEDDING_MODEL,

        model_kwargs={

            "device": "cpu"

        },

        encode_kwargs={

            "normalize_embeddings": True

        }

    )

    return embedding_model


# =========================================================
# DISPLAY INFORMATION
# =========================================================

def display_information():

    print("\n" + "=" * 60)

    print("Embedding Model Loaded Successfully")

    print("=" * 60)

    print(
        f"Model Name : "
        f"{EMBEDDING_MODEL}"
    )

    print("=" * 60)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print("\nLoading Embedding Model.....")

    model = load_embedding_model()

    display_information()

    # test embedding generation

    sample_text = (
        "Button Button is an English lesson."
    )

    vector = model.embed_query(
        sample_text
    )

    print("\nEmbedding Test : SUCCESS")

    print(
        f"Embedding Dimension : "
        f"{len(vector)}"
    )

    print(
        f"Vector Generated : "
        f"{len(vector) > 0}"
    )