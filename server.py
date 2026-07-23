"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
server.py

Purpose:
--------
1. FastAPI Integration.
2. Educational Question Answering API.
3. Health Check API.
4. JSON Response Generation.
5. Error Handling.
6. Source Citation Support.
7. Root API Support.
8. Favicon API Support.

=========================================================
"""


# =========================================================
# IMPORT REQUIRED LIBRARIES
# =========================================================

from fastapi import FastAPI
from fastapi.responses import Response
from pydantic import BaseModel

from generation import generate_response


# =========================================================
# CREATE FASTAPI APP
# =========================================================

app = FastAPI(

    title="Punjab Board Educational RAG System",

    description=(
        "Educational Question Answering System "
        "using Retrieval-Augmented Generation (RAG)."
    ),

    version="1.0.0"

)


# =========================================================
# REQUEST MODEL
# =========================================================

class QuestionRequest(BaseModel):

    question: str


# =========================================================
# ROOT API
# =========================================================

@app.get("/")
def root():

    return {

        "message":
        "Punjab Board Educational RAG System",

        "version":
        "1.0.0",

        "status":
        "running",

        "documentation":
        "/docs",

        "health_check":
        "/health",

        "ask_question":
        "/ask"

    }


# =========================================================
# FAVICON API
# =========================================================

@app.get(
    "/favicon.ico",
    include_in_schema=False
)
def favicon():

    return Response(

        content=b"",

        media_type="image/x-icon"

    )


# =========================================================
# HEALTH CHECK API
# =========================================================

@app.get("/health")
def health():

    return {

        "status":
        "running",

        "message":
        "Punjab Board Educational RAG System is running successfully."

    }


# =========================================================
# ASK QUESTION API
# =========================================================

@app.post("/ask")
def ask_question(
        request: QuestionRequest
):

    try:

        question = (

            request.question

            .strip()

        )


        # Empty Question
        if len(question) == 0:

            return {

                "success": False,

                "error":
                "Question cannot be empty."

            }


        # Generate Educational Response
        answer, results = (

            generate_response(

                question

            )

        )


        # Store Sources
        sources = []


        for document, score in results:


            metadata = (

                document.metadata

            )


            source = {

                "source":

                metadata.get(
                    "source"
                ),


                "chapter":

                metadata.get(
                    "chapter"
                ),


                "book_type":

                metadata.get(
                    "book_type"
                )

            }


            # Avoid Duplicate Sources
            if source not in sources:

                sources.append(

                    source

                )


        return {

            "success": True,

            "question": question,

            "answer": answer,

            "total_sources":
            len(sources),

            "sources":
            sources

        }


    except Exception as error:


        return {

            "success": False,

            "error":
            str(error)

        }