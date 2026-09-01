# InsightRAG

A production-oriented Retrieval-Augmented Generation (RAG) system designed to provide accurate, context-aware answers from enterprise knowledge sources. InsightRAG combines document ingestion, vector search, metadata-aware retrieval, reranking, and LLM-powered response generation to deliver reliable question-answering capabilities.

## Features

* Document ingestion and chunking pipeline
* Vector embeddings using FastEmbed
* PostgreSQL + pgvector for vector storage
* Metadata-aware retrieval
* Semantic search and similarity matching
* Reranking for improved retrieval quality
* FastAPI-based REST APIs
* Evaluation framework with retrieval metrics
* Support for multiple LLM providers

## Architecture

```text
Documents
    │
    ▼
Ingestion Pipeline
    │
    ├── Chunking
    ├── Metadata Extraction
    └── Embedding Generation
    │
    ▼
PostgreSQL + pgvector
    │
    ▼
Retriever
    │
    ▼
Reranker
    │
    ▼
LLM
    │
    ▼
Final Response
```

## Tech Stack

### Backend

* Python
* FastAPI
* Uvicorn

### Vector Search

* PostgreSQL
* pgvector
* FastEmbed

### AI / LLM

* LangChain
* Groq
* Mistral AI

### Deployment

* Docker
* Docker Compose

## Project Structure

```text
InsightRAG/
│
├── ingestion.py
├── index_documents.py
├── rag.py
├── vector_store.py
├── llm.py
├── langchain_embeddings.py
├── evaluate.py
├── analyze_metrics.py
│
├── data/
├── docs/
├── tests/
│
├── requirements.txt
├── Dockerfile
└── README.md
```

## Installation

### Clone Repository

```bash
git clone https://github.com/sheetalsawkare/InsightRAG.git
cd InsightRAG
```

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_key
MISTRAL_API_KEY=your_key
DATABASE_URL=postgresql://user:password@localhost:5432/insightrag
```

## Index Documents

```bash
python index_documents.py
```

## Run API Server

```bash
uvicorn main:app --reload
```

API Documentation:

```text
http://localhost:8000/docs
```

## Evaluation Results

The retrieval pipeline was evaluated using a custom evaluation harness.

| Metric      | Score |
| ----------- | ----- |
| Recall@5    | 0.90  |
| Precision@5 | 0.20  |
| HitRate@5   | 0.95  |
| MRR         | 0.95  |

## Performance Metrics

| Metric          | Value |
| --------------- | ----- |
| Average Latency | 3.08s |
| P50 Latency     | 3.00s |
| P95 Latency     | 3.24s |
| Maximum Latency | 3.27s |

## Sample Query

```text
Question:
What were the shipment delays reported in Q2?

Process:
1. Retrieve relevant chunks
2. Apply metadata filtering
3. Rerank results
4. Generate grounded response

Output:
A context-aware answer supported by retrieved documents.
```

## Future Improvements

* Hybrid search (BM25 + Vector Search)
* Query rewriting
* Multi-agent workflows
* Streaming responses
* Evaluation dashboard
* Observability with LangSmith
* Advanced reranking models

## Author

Sheetal Sawkare

Backend Developer | AI Engineer

Focused on Generative AI, RAG Systems, FastAPI, PostgreSQL, and Agentic AI Applications.
