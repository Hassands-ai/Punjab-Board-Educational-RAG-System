# Punjab Board Educational RAG System

## Overview

Punjab Board Educational RAG System is an Educational Question Answering System developed using Retrieval-Augmented Generation (RAG). The system is designed to assist Punjab Board Class-11 students by answering educational queries from the provided textbook and guidebook materials.

The project uses OCR-based educational content, text preprocessing, chunking, embeddings, ChromaDB vector storage, semantic retrieval, and Groq LLM integration to generate grounded and hallucination-free responses.

---

## Features

- Educational Question Answering
- Retrieval-Augmented Generation (RAG)
- OCR-based Text Processing
- Semantic Search using ChromaDB
- Hallucination Prevention
- Grounded Responses
- Source Citation Support
- Query Normalization
- Vector Store Caching
- Fast and Efficient Retrieval
- Groq LLM Integration
- Terminal-based Testing Support
- FastAPI Ready
- Streamlit Ready

---

## Technologies Used

- Python
- LangChain
- ChromaDB
- Sentence Transformers
- HuggingFace Embeddings
- Groq API
- FastAPI
- Streamlit
- PyTorch
- Python Dotenv

---

## Project Workflow

```
PDF Files
     ↓
OCR Processing
     ↓
Text Cleaning
     ↓
Chunking
     ↓
Embeddings Generation
     ↓
ChromaDB Vector Store
     ↓
Semantic Retrieval
     ↓
Query Normalization
     ↓
Groq LLM
     ↓
Grounded Response Generation
     ↓
Educational Answer
```

---

## Project Structure

```
RAG-English-Assistant/

│
├── data/
├── grammar/
├── textbook/
├── studyplusplus/
├── freeilm/
│
├── load_data.py
├── text_cleaner.py
├── chunking.py
├── embeddings.py
├── vector_store.py
├── retriever.py
├── generation.py
│
├── app.py
├── server.py
│
├── requirements.txt
├── .env.example
├── README.md
│
└── vector_db/
```

---

## Installation

```bash
git clone <repository-link>

cd RAG-English-Assistant

pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file and add:

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

## Running the Project

### Create Vector Database

```bash
python vector_store.py
```

### Run Educational Assistant

```bash
python generation.py
```

### Run FastAPI Server

```bash
uvicorn server:app --reload
```

### Run Streamlit Application

```bash
streamlit run app.py
```

---

## Example Queries

```
What are quotation marks?

Explain punctuation.

Write a leave application.

Summarize Button Button.

Explain formal letters.

Write a complaint letter.

Explain Khatam-un-Nabiyeen.
```

---

## Hallucination Prevention

The system only answers educational questions using the indexed educational materials. If relevant information is unavailable, it responds with:

> "I couldn't find relevant information inside the indexed educational material."

This prevents misleading or fabricated responses.

---

## Author

### Hassan Iqbal

- MS Data Science
- University of Lahore
- Generative AI Intern – National Centre of Artificial Intelligence (NCAI), UET Lahore

---

## License

This project is developed for educational and academic purposes.
