# Fraud Analysis RAG Knowledge Graph

## Overview

This project is an AI-powered document intelligence system designed to support the analysis of complex documentary evidence in fraud, corruption, financial crime, compliance, and investigative environments.

The system combines:

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Knowledge Graph construction
- Obsidian-based relationship exploration

to transform large unstructured documents into an interactive investigation environment.

The objective is not only to answer questions about a document, but also to uncover, visualize, and explore the network of relationships hidden within it.

---

## Demonstration Case

For demonstration purposes, the project was developed using the public judgment of the Bárcenas case, one of the most significant corruption and illicit financing investigations in recent Spanish political history.

Source document:

https://es.scribd.com/document/535651682/2021-10-28-Sentencia-Papeles-de-Barcenas

The judgment provides an ideal case study because it contains:

- Multiple actors
- Corporate entities
- Financial transactions
- Institutional relationships
- Documentary evidence
- Complex factual narratives

The same methodology can be applied to any large document collection involving fraud, compliance, investigations, audits, due diligence processes, or intelligence analysis.

---

## Project Goal

Traditional document review becomes increasingly difficult as the volume of information grows and relationships become more complex.

The goal of this project is to augment human analysis by providing:

- Semantic search across large documents
- Grounded question answering
- Entity extraction
- Relationship discovery
- Graph-based exploration
- Evidence-supported investigation workflows

The system allows investigators to move from isolated facts to a connected understanding of the underlying network.

---

## Why Combine RAG and Knowledge Graphs?

Most RAG systems excel at retrieving information and answering questions.

However, complex fraud investigations often require understanding how people, organizations, transactions, and events relate to one another.

This project combines:

### RAG

To locate relevant information and answer questions grounded in the source document.

### LLMs

To interpret context and extract structured information.

### Knowledge Graphs

To represent relationships between entities.

### Obsidian

To visually explore the resulting network and navigate relationships in an intuitive way.

This combination enables both document-level understanding and network-level investigation.

---

## Main Features

- PDF text extraction
- Structural document analysis
- Semantic chunking
- Multilingual embeddings
- Similarity search
- Retrieval-Augmented Generation
- Streamlit conversational interface
- Entity extraction
- Relationship extraction
- Knowledge graph generation
- Obsidian vault export

---

## Investigation Workflow

```text
Source Document
        ↓
Page Extraction
        ↓
Legal / Structural Segmentation
        ↓
Semantic Chunking
        ↓
Embedding Generation
        ↓
Similarity Search
        ↓
Retrieval-Augmented Generation
        ↓
Question Answering
        ↓
Entity Extraction
        ↓
Relationship Extraction
        ↓
Graph Consolidation
        ↓
Obsidian Knowledge Graph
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

## Use Cases

The methodology demonstrated in this repository can be applied to:

- Fraud investigations
- Financial crime analysis
- Anti-corruption investigations
- Internal audits
- Regulatory compliance
- Corporate intelligence
- Due diligence
- Risk analysis
- Legal document review
- Large-scale documentary analysis

---

## Streamlit Application

The project includes a Streamlit-based interface that allows users to interact with the source document through natural language.

### Run the application

```bash
cd app/streamlit_app
streamlit run app.py
```

---

## Security Note

API keys and private documents are intentionally excluded from this repository.

Generated data, embeddings, processed outputs, and Obsidian exports are also excluded to keep the repository lightweight and reproducible.

---

## Status

This project is a working prototype demonstrating how Retrieval-Augmented Generation, Large Language Models, and Knowledge Graphs can be combined to support the investigation and analysis of complex documentary evidence.

The project illustrates a practical approach to uncovering hidden relationships, understanding organizational structures, and exploring complex fraud or corruption schemes through AI-assisted analysis.