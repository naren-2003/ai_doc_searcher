# AI Google Docs Assistant

A Retrieval-Augmented Generation (RAG) system that allows users to query Google Docs using a local LLM.

## Features

- Query Google Docs using natural language
- Retrieval-Augmented Generation (RAG)
- Local LLM using Ollama (phi3)
- Vector search using ChromaDB
- Displays source document for each answer
- Simple Streamlit UI

## Architecture

Google Docs → Document Loader → Chunking → Embeddings → Vector DB → Retriever → LLM → Answer

## Tech Stack

- Python
- LangChain
- ChromaDB
- Ollama
- Streamlit
- Google Drive API

## Setup

### 1. Clone repository
git clone https://github.com/naren-2003/ai-google-docs-assistant.git

### 2. Install dependencies
pip install -r requirements.txt


### 3. Install Ollama models
ollama pull phi3
ollama pull nomic-embed-text


### 4. Add Google credentials

Place your service account file:
credentials.json


### 5. Build vector database
python scripts/build_db.py


### 6. Run the app
streamlit run app/ui.py

## Example

Question:
What is robotics?

Answer:
Robotics is an interdisciplinary field of engineering...


Source:
AI Manufacturing Notes


## Project Purpose

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Vector search systems
- LLM integration
- Document-based QA systems

## Future Improvements

- Add similarity score
- Add multi-document search
- Deploy to cloud