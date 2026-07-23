"""
=========================================================
Punjab Board Educational RAG System

Module:
-------
app.py

Purpose:
--------
1. Professional Streamlit Dashboard.
2. Educational Question Answering.
3. Attractive UI Design.
4. Source Citation Support.
5. Fast Educational Responses.
6. Top-3 Authentic Sources Only.

=========================================================
"""


# =========================================================
# IMPORT REQUIRED LIBRARIES
# =========================================================

import streamlit as st

from generation import generate_response


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(

    page_title="Punjab Board Educational RAG System",

    page_icon="📚",

    layout="wide",

    initial_sidebar_state="collapsed"

)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(

"""

<style>


.main-title{

font-size:48px;

font-weight:800;

text-align:center;

color:#0D47A1;

padding-bottom:5px;

}


.sub-title{

font-size:22px;

text-align:center;

color:#616161;

padding-bottom:15px;

}


.author{

font-size:17px;

text-align:center;

color:#424242;

}


.answer-box{

padding:25px;

border-radius:15px;

border:2px solid #4CAF50;

background-color:#F7FFF7;

}


.source-box{

padding:15px;

border-radius:15px;

border:1px solid #BDBDBD;

background-color:#FAFAFA;

margin-bottom:10px;

}


.footer{

font-size:16px;

text-align:center;

padding-top:20px;

color:#757575;

}


</style>

""",

unsafe_allow_html=True

)


# =========================================================
# HEADER
# =========================================================

st.markdown(

'<p class="main-title">Punjab Board Educational RAG System</p>',

unsafe_allow_html=True

)


st.markdown(

'<p class="sub-title">Retrieval-Augmented Generation (RAG) Based Educational Assistant</p>',

unsafe_allow_html=True

)


st.markdown(

'<p class="author"><b>Developed By Hassan Iqbal</b><br>MS Data Science | Generative AI Intern (NCAI - UET Lahore)</p>',

unsafe_allow_html=True

)


st.divider()


# =========================================================
# SESSION STATES
# =========================================================

if "answer" not in st.session_state:

    st.session_state.answer = ""


if "results" not in st.session_state:

    st.session_state.results = []


# =========================================================
# QUESTION INPUT
# =========================================================

question = st.text_area(

    "Ask Your Educational Question",

    height=140,

    placeholder=(
        "Examples:\n\n"
        "• What are quotation marks?\n"
        "• Explain punctuation.\n"
        "• Write a leave application.\n"
        "• Explain Team Moon.\n"
        "• What is a formal letter?"
    )

)
# =========================================================
# BUTTONS
# =========================================================

col1, col2 = st.columns(2)


with col1:

    submit = st.button(

        "Get Educational Answer",

        use_container_width=True

    )


with col2:

    clear = st.button(

        "Clear Response",

        use_container_width=True

    )


# =========================================================
# CLEAR RESPONSE
# =========================================================

if clear:

    st.session_state.answer = ""

    st.session_state.results = []

    st.rerun()


# =========================================================
# GENERATE RESPONSE
# =========================================================

if submit:


    if len(question.strip()) == 0:


        st.warning(

            "Please enter an educational question."

        )


    else:


        with st.spinner(

            "Generating Educational Response..."

        ):


            try:


                answer, results = (

                    generate_response(

                        question

                    )

                )


                st.session_state.answer = (

                    answer

                )


                st.session_state.results = (

                    results

                )


            except Exception as error:


                st.error(

                    f"Error : {error}"

                )


# =========================================================
# DISPLAY ANSWER
# =========================================================

if st.session_state.answer:


    st.divider()


    st.subheader(

        "Educational Answer"

    )


    st.success(

        st.session_state.answer

    )


# =========================================================
# DISPLAY SOURCES
# =========================================================

if len(

        st.session_state.results

) > 0:


    st.divider()


    st.subheader(

        "Educational Sources"

    )


    shown_sources = set()

    counter = 0


    for document, score in (

            st.session_state.results

    ):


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


        shown_sources.add(

            key

        )


        counter += 1


        st.markdown(

f"""
##### Source {counter}

- **Source :** {source_name}
- **Chapter :** {chapter_name}
- **Book Type :** {book_type}

---
"""

        )


        # ONLY TOP-3 SOURCES
        if counter == 3:

            break
        # =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:


    st.title("Project Information")


    st.info(

        """
        Punjab Board Educational
        RAG System

        -----------------------

        Features:

        • Educational QA

        • Lesson Explanations

        • Applications

        • Formal Letters

        • Grammar Assistance

        • Source Citation

        • Hallucination Prevention

        • Fast Retrieval

        • Groq Integration

        • ChromaDB Vector Search

        """
    )


    st.success(

        """
        Technology Stack

        ------------------

        • Python

        • Streamlit

        • Groq

        • ChromaDB

        • LangChain

        • FastAPI

        • Sentence Transformers

        • RAG Pipeline
        """

    )


# =========================================================
# FOOTER
# =========================================================

st.divider()


st.markdown(

"""
<div class='footer'>

<b>Punjab Board Educational RAG System</b>

<br><br>

Retrieval-Augmented Generation (RAG)
Based Educational Assistant

<br><br>

<b>Developed By Hassan Iqbal</b>

<br>

MS Data Science | University of Lahore

<br>

Generative AI Intern

<br>

National Centre of Artificial Intelligence (NCAI)
UET Lahore

<br><br>

<b>Educational Responses are Generated ONLY from Indexed Educational Material.</b>

</div>
""",

unsafe_allow_html=True

)