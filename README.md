# 📄 RAG PDF Bot — Retrieval Augmented Generation System

This project implements a complete **RAG (Retrieval-Augmented Generation)** pipeline that allows you to ask questions about a PDF document.

It performs:

- PDF text extraction
- Cleaning & preprocessing
- Hybrid chunking
- Sentence-Transformer embeddings
- FAISS vector database
- Similarity search
- RAG prompt construction
- Local LLM answering (FLAN-T5)
- Source-aware responses

---

## 🚀 Features

- Ask natural language questions about any PDF
- Local embeddings + vector search
- Offline-friendly pipeline
- Modular architecture
- GitHub-ready project layout
- Virtual environment support

---

## 📁 Project Structure

RAG_PDF_BOT/
│
├── data/
│ └── sample.pdf
│
├── src/
│ ├── pdf_loader.py
│ ├── cleaner.py
│ ├── chunking.py
│ ├── embeddings.py
│ ├── vector_store.py
│ ├── retrieval.py
│ ├── rag.py
│ └── main.py
│
├── requirements.txt
├── .gitignore
├── README.md
└── venv/ (ignored)