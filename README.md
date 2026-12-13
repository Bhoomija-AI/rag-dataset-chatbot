# RAG-Based Dataset Chatbot

Answers questions strictly from a CSV/JSON dataset.

**Flow:** question → MiniLM embedding → FAISS → top-k records → Groq LLM → grounded answer → Streamlit

## Setup (Python 3.10+)
    python -m venv venv
    venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env         # macOS/Linux: cp

Put a free key from console.groq.com into `.env`.

## Run
    streamlit run app.py
    python run_tests.py            # writes test_report.md

## Grounding
1. Records scoring below the similarity threshold are dropped. If none remain, the fallback is returned without calling the LLM.
2. The prompt limits the LLM to the retrieved context, at temperature 0.

## Features
Data cleaning, source rows with scores, chat history, dataset upload (CSV or JSON list of records).

## Dataset
`data/college_faq.csv` is fictional sample data, including one duplicate and one incomplete row to demonstrate cleaning.

## Limitations
Each question is answered on its own (follow-ups such as "and for MBA?" lack context). Rows with any empty field are dropped.

## LLM options
Choose Groq or Ollama in the sidebar. For Ollama, install it, run `ollama pull llama3.2` and keep it running. Command line: `python run_tests.py Ollama`.

## Evaluation page
Choose "Evaluation" in the sidebar to see hit rate@k, mean reciprocal rank and answer checks. The checks match keywords, so review grounding by hand.

## Project files
`rag.py` (data, embeddings, index, LLM), `app.py` (UI), `evaluation.py` (tests and metrics), `run_tests.py` (report).
