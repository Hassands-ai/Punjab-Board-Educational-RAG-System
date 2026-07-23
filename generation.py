"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
generation.py

Purpose:
--------
1. Educational Question Answering.
2. Grounded Response Generation.
3. Hallucination Prevention.
4. Groq Integration.
5. Context Validation.
6. Source Citation.
7. Educational RAG Generation Pipeline.

=========================================================
"""


# =========================================================
# IMPORT REQUIRED LIBRARIES
# =========================================================

import os

from dotenv import load_dotenv
from groq import Groq

from retriever import retrieve_documents


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()


API_KEY = os.getenv(

    "GROQ_API_KEY"

)


if not API_KEY:

    raise ValueError(

        "GROQ_API_KEY not found "
        "inside .env file."

    )


# =========================================================
# LOAD GROQ CLIENT
# =========================================================

client = Groq(

    api_key=API_KEY

)


# =========================================================
# MODEL CONFIGURATION
# =========================================================

MODEL_NAME = (

    "llama-3.3-70b-versatile"

)


# =========================================================
# GLOBAL CONFIGURATION
# =========================================================

MAX_CONTEXT_LENGTH = 12000


SAFE_RESPONSE = (

    "I couldn't find relevant "
    "information inside the "
    "indexed educational material."

)


# =========================================================
# GROQ CONFIGURATION
# =========================================================

TEMPERATURE = 0.1

MAX_TOKENS = 1500

TOP_P = 0.95


# =========================================================
# SYSTEM STATUS
# =========================================================

print("\n" + "="*60)

print(

    "Groq Successfully Loaded."

)

print(

    f"Current Model : {MODEL_NAME}"

)

print(

    f"Max Context   : {MAX_CONTEXT_LENGTH}"

)

print("="*60)


# =========================================================
# BUILD CONTEXT
# =========================================================

def build_context(results):
    """
    Build educational context.
    """

    context = []

    total_length = 0


    for document, score in results:


        text = (

            document.page_content

            .strip()

        )


        if total_length + len(text) > MAX_CONTEXT_LENGTH:

            break


        context.append(

            text

        )


        total_length += (

            len(text)

        )


    return "\n\n".join(context)


# =========================================================
# BUILD PROMPT
# =========================================================

def build_prompt(
        query,
        context
):

    """
    Educational Prompt Engineering.
    """


    prompt = f"""

You are an Educational Assistant
for Punjab Board Class-11 Students.


STRICT RULES
------------

1. Answer ONLY from the provided context.

2. Never use your own knowledge.

3. Never hallucinate.

4. Never assume missing information.

5. If the answer is unavailable,
reply EXACTLY with:

"{SAFE_RESPONSE}"


6. Educational responses must be:

- accurate
- grounded
- well structured
- easy to understand


7. For lesson summaries:

- provide complete summaries.


8. For applications:

- provide complete applications
with proper format and body.


9. For formal letters:

- provide complete formal letters.


10. For essays:

- provide detailed educational
explanations.


11. For grammar questions:

- provide definitions
- provide rules
- provide examples ONLY if they
exist inside the provided context.


12. For lesson explanations:

- provide detailed explanations
using all relevant retrieved chunks.


13. If multiple retrieved chunks
belong to the same lesson,
combine their information before
generating the answer.


=================================================

CONTEXT:

{context}


=================================================

QUESTION:

{query}


=================================================

ANSWER:

"""

    return prompt


# =========================================================
# VALIDATE RESPONSE
# =========================================================

def validate_response(
        response
):

    """
    Validate generated response.
    """

    if not response:

        return False


    if len(response.strip()) == 0:

        return False


    return True
# =========================================================
# GENERATE RESPONSE
# =========================================================

def generate_response(
        query
):
    """
    Generate grounded educational responses.
    """

    # Retrieve Educational Chunks
    results = (

        retrieve_documents(

            query=query

        )

    )


    # No Relevant Context Found
    if len(results) == 0:

        return (

            SAFE_RESPONSE,

            []

        )


    # Build Context
    context = (

        build_context(

            results

        )

    )


    # Additional Safety Check
    if len(context.strip()) == 0:

        return (

            SAFE_RESPONSE,

            []

        )


    # Build Prompt
    prompt = (

        build_prompt(

            query,

            context

        )

    )


    # Generate Response
    response = (

        client.chat.completions.create(

            model=MODEL_NAME,

            messages=[

                {

                    "role": "user",

                    "content": prompt

                }

            ],

            temperature=TEMPERATURE,

            max_tokens=MAX_TOKENS,

            top_p=TOP_P

        )

    )


    answer = (

        response

        .choices[0]

        .message

        .content

    )


    # Validate Response
    if not validate_response(

            answer

    ):

        answer = (

            SAFE_RESPONSE

        )


    return (

        answer,

        results

    )


# =========================================================
# DISPLAY SOURCES
# =========================================================

def display_sources(
        results
):
    """
    Display TOP-3 Authentic Sources.
    """

    if len(results) == 0:

        return


    print("\n")
    print("=" * 60)
    print("EDUCATIONAL SOURCES")
    print("=" * 60)


    shown_sources = set()

    source_count = 0


    for document, score in results:


        metadata = (

            document.metadata

        )


        source_name = (

            metadata.get(

                "source"

            )

        )


        chapter_name = (

            metadata.get(

                "chapter"

            )

        )


        book_type = (

            metadata.get(

                "book_type"

            )

        )


        key = (

            source_name,

            chapter_name

        )


        # Remove Duplicate Sources
        if key in shown_sources:

            continue


        shown_sources.add(key)

        source_count += 1


        print(

            f"\nSource {source_count}"

        )


        print(

            f"Source      : "

            f"{source_name}"

        )


        print(

            f"Chapter     : "

            f"{chapter_name}"

        )


        print(

            f"Book Type   : "

            f"{book_type}"

        )


        print(

            "-" * 40

        )


        # ONLY TOP-3 SOURCES
        if source_count == 3:

            break


# =========================================================
# MAIN FUNCTION
# =========================================================

if __name__ == "__main__":

    while True:


        query = input(

            "\nAsk Question (exit): "

        ).strip()


        # EXIT
        if query.lower() == "exit":

            print(

                "\nThank You."

            )

            break


        # EMPTY QUERY
        if len(query) == 0:

            print(

                "\nInvalid or Empty Query."

            )

            continue


        try:


            answer, results = (

                generate_response(

                    query

                )

            )


            print("\n")
            print("=" * 60)
            print("ANSWER")
            print("=" * 60)

            print(

                answer

            )


            # Display Sources
            if len(results) > 0:

                display_sources(

                    results

                )


        except Exception as error:


            print("\nERROR")

            print(error)