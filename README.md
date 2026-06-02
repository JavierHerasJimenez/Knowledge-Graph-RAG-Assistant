# Advanced AI Assistant for Complex Document Analysis

## Overview

This project is an AI-assisted system designed for the analysis of complex documents through Retrieval-Augmented Generation (RAG) and graph-based entity exploration.

The system processes long legal or technical documents, extracts their content, generates semantic embeddings, enables question answering over the document, and builds a relationship graph between relevant entities using Obsidian.

---

## Objective

The objective of this project is to transform complex unstructured documents into an interactive analysis environment.

The system allows users to:

- Ask natural language questions about the document
- Retrieve the most relevant text fragments
- Generate grounded AI answers using RAG
- Extract people, legal entities, and relationships
- Explore entity connections through an Obsidian knowledge graph

---

## Main Features

- PDF text extraction
- Legal / structural document chunking
- Multilingual semantic embeddings
- Semantic search over document fragments
- Retrieval-Augmented Generation (RAG)
- Streamlit-based interactive assistant
- Entity and relationship extraction
- Graph consolidation and normalization
- Obsidian vault export for relationship exploration

---

## Project Pipeline

```text
PDF Document
    ↓
Page Extraction
    ↓
Legal / Structural Sections
    ↓
Text Chunking
    ↓
Embedding Generation
    ↓
Semantic Search
    ↓
Retrieval-Augmented Generation
    ↓
AI Question Answering
    ↓
Entity and Relationship Extraction
    ↓
Graph Consolidation
    ↓
Obsidian Knowledge Graph
```

---

## Project Structure

```text
chatbot_info/
│
├── app/
│   └── streamlit_app/
│       └── app.py
│
├── notebooks/
│   └── Info_chatbot.ipynb
│
├── examples/
│
├── docs/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── graphs/
│
├── visualization/
│   └── obsidian_vault/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Technologies Used

- Python
- OpenAI API
- Streamlit
- SentenceTransformers
- NumPy
- Pandas
- PyPDF
- Obsidian
- JSON / JSONL

---

## Retrieval-Augmented Generation

The project uses a RAG architecture to answer questions over the source document.

### Process

1. The document is divided into structured chunks.
2. Each chunk is converted into a semantic embedding.
3. A user question is embedded.
4. The most similar chunks are retrieved.
5. The retrieved context is passed to an OpenAI model.
6. The model generates a grounded answer based exclusively on the retrieved fragments.

---

## Knowledge Graph and Obsidian

In addition to RAG, the project extracts entities and relationships from the document.

The extracted graph focuses on:

- People
- Legal entities
- Roles
- Payments
- Economic relationships
- Institutional links
- Supporting evidence from the source document

The resulting graph is exported as an Obsidian vault, where each entity becomes a Markdown note and relationships are represented through wiki-style links.

---

## Streamlit Application

The project includes a Streamlit interface that allows users to interact with the document through natural language questions.

### Run the application

```bash
cd app/streamlit_app
streamlit run app.py
```

---

## Security Note

API keys and private documents are not included in this repository.

The following resources are intentionally excluded:

- API keys
- Original PDF documents
- Generated embeddings
- Processed JSON / JSONL files
- Obsidian generated vaults
- Large model files

---

## Status

This project is a working prototype for AI-assisted complex document analysis.

It demonstrates how Retrieval-Augmented Generation, semantic search, large language models, and graph-based knowledge representation can be combined to support the analysis of long and complex documents.

---

