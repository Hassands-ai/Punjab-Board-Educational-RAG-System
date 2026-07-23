"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
retriever.py

Purpose:
--------
1. Validate user queries.
2. Normalize educational queries.
3. Improve retrieval quality.
4. Load ChromaDB only once.
5. Apply query boosting.
6. Remove duplicate results.
7. Return best educational chunks.

=========================================================
"""


# =========================================================
# IMPORT REQUIRED LIBRARIES
# =========================================================

from typing import List, Tuple

from langchain_core.documents import Document

from vector_store import load_vector_store


# =========================================================
# GLOBAL CONFIGURATION
# =========================================================

TOP_K = 75

FINAL_RESULTS = 7


# =========================================================
# GLOBAL CACHE
# =========================================================

VECTOR_STORE = None


# =========================================================
# LOAD VECTOR STORE ONLY ONCE
# =========================================================

def get_vector_store():

    """
    Load ChromaDB only once.
    """

    global VECTOR_STORE


    if VECTOR_STORE is None:

        print("\nLoading Vector Store.....")

        VECTOR_STORE = load_vector_store()

        print(
            "\nVector Store Successfully Loaded."
        )


    return VECTOR_STORE


# =========================================================
# VALIDATE QUERY
# =========================================================

def validate_query(query: str) -> bool:

    """
    Validate user query.
    """

    if not query:

        return False


    query = query.strip()


    if len(query) < 3:

        return False


    return True


# =========================================================
# NORMALIZE QUERY
# =========================================================

def normalize_query(query: str) -> str:

    """
    Normalize educational queries.
    """

    query = query.lower()

    query = query.replace("-", " ")

    query = query.strip()

    return query


# =========================================================
# QUERY BOOSTING
# =========================================================

def boost_query(query: str) -> str:

    """
    Improve retrieval quality.
    """


    if "application" in query:

        query += (
            " grammar application "
            "formal application"
        )


    if "leave" in query:

        query += (
            " leave application "
            "grammar application"
        )


    if "letter" in query:

        query += (
            " formal letter "
            "grammar letters"
        )


    if "complaint" in query:

        query += (
            " complaint letter "
            "formal letter"
        )


    if "essay" in query:

        query += (
            " essay writing "
            "composition"
        )


    if "summary" in query:

        query += (
            " lesson summary "
            "chapter explanation"
        )


    if "summarize" in query:

        query += (
            " lesson summary "
            "chapter explanation"
        )


    if "explain" in query:

        query += (
            " lesson explanation "
            "educational content"
        )


    if "punctuation" in query:

        query += (
            " grammar punctuation"
        )


    if "quotation" in query:

        query += (
            " quotation marks "
            "grammar punctuation"
        )


    if "question mark" in query:

        query += (
            " question marks "
            "grammar punctuation"
        )


    if "comma" in query:

        query += (
            " commas "
            "grammar punctuation"
        )


    if "button button" in query:

        query += (
            " button button "
            "lesson summary"
        )


    if "khatam" in query:

        query += (
            " khatam un nabiyeen "
            "lesson summary"
        )


    return query
# =========================================================
# REMOVE DUPLICATE RESULTS
# =========================================================

def remove_duplicate_results(results):

    """
    Remove duplicate educational chunks.
    """

    unique_results = []

    visited = set()


    for document, score in results:


        metadata = document.metadata


        key = (

            metadata.get("source"),

            metadata.get("chapter")

        )


        if key in visited:

            continue


        visited.add(key)


        unique_results.append(

            (document, score)

        )


    return unique_results


# =========================================================
# RETURN FINAL RESULTS
# =========================================================

def get_final_results(results):

    """
    Return TOP educational chunks.
    """

    return results[:FINAL_RESULTS]


# =========================================================
# RETRIEVE DOCUMENTS
# =========================================================

def retrieve_documents(
        query: str,
        top_k: int = TOP_K

) -> List[Tuple[Document, float]]:


    """
    Retrieve educational chunks.
    """


    # Validate Query
    if not validate_query(query):

        raise ValueError(

            "Invalid or Empty Query."

        )


    # Normalize Query
    query = normalize_query(query)


    # Query Boosting
    query = boost_query(query)


    # Load Vector Store
    vector_store = get_vector_store()


    # Retrieve Results
    results = (

        vector_store

        .similarity_search_with_score(

            query=query,

            k=top_k

        )

    )


    # No Results Found
    if len(results) == 0:

        return []


    # Best Scores First
    results = sorted(

        results,

        key=lambda x: x[1]

    )


    # Remove Duplicate Sources
    results = remove_duplicate_results(

        results

    )


    # Return TOP Results
    results = get_final_results(

        results

    )


    return results


# =========================================================
# DISPLAY RESULTS
# =========================================================

def display_results(results):

    """
    Display retrieved results.
    """


    if len(results) == 0:

        print(

            "\nNo relevant educational "
            "content found."

        )

        return


    print("\n" + "="*60)
    print("Retrieved Sources")
    print("="*60)


    for index, (document, score) in enumerate(results):


        metadata = document.metadata


        print(

            f"\nResult : {index+1}"

        )


        print(

            f"Similarity Score : "
            f"{round(score,4)}"

        )


        print(

            f"Source           : "
            f"{metadata.get('source')}"

        )


        print(

            f"Chapter          : "
            f"{metadata.get('chapter')}"

        )


        print(

            f"Book Type        : "
            f"{metadata.get('book_type')}"

        )


        print(

            f"Chunk ID         : "
            f"{metadata.get('chunk_id')}"

        )


        print("-"*40)


# =========================================================
# MAIN FUNCTION
# =========================================================

if __name__ == "__main__":


    query = input(

        "\nEnter Your Question : "

    ).strip()


    try:


        print(

            "\nRetrieving Documents....."

        )


        final_results = (

            retrieve_documents(

                query=query

            )

        )


        print("\n" + "="*60)

        print(

            f"Final Results : "

            f"{len(final_results)}"

        )

        print("="*60)


        if len(final_results) == 0:


            print(

                "\nNo relevant educational "
                "content was found."

            )


        else:


            display_results(

                final_results

            )


            document = (

                final_results[0][0]

            )


            print(

                "\nSample Retrieved Context:\n"

            )


            print(

                document.page_content[:700]

            )


    except Exception as error:


        print("\nERROR")

        print(error)