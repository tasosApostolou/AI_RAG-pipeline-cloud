


# RAG AI Knowledge Assistant

![alt text](screenshots\chat.png)
![Demo Image](screenshots\chat.png)
![alt text](screenshots\eval-response.png)
![alt text](screenshots\sources.png)
![alt text](screenshots\analytics.png)
![alt text](screenshots\documents.png)
![alt text](screenshots\settings.png)


This project is a simple Retrieval-Augmented Generation (RAG) application designed for intelligent document question-answering over private knowledge bases.

The platform allows users to upload documents, index them into a vector database, retrieve relevant contextual chunks, and generate grounded AI responses with transparent source attribution evaluating result and reasoning.

Built with FastAPI simple architecture using LangChain, ChromaDB, OpenAI embeddings, and Angular, the system combines conversational retrieval, evaluation pipelines, analytics, and customizable assistant personas into a single end-to-end application.


---

# Features

## AI Document Question Answering

Users can ask natural language questions over uploaded documents.

The assistant retrieves relevant context from the vector database and generates answers grounded only in retrieved information.

### Supported document formats

- PDF
- TXT
- Markdown
- DOCX

### Document pipeline

Documents are:

- Loaded via LangChain Document Loaders
- Split using `RecursiveCharacterTextSplitter`
- Embedded with `OpenAIEmbeddings`
- Stored in `ChromaDB`

---

# Retrieval-Augmented Generation (RAG)

The application implements a modular RAG pipeline with clear separation of concerns.

## Ingestion Layer

Responsible for:

- Document loading
- Text extraction
- Chunking
- Metadata normalization
- Duplicate detection
- Vector storage insertion

### Technologies

- LangChain loaders
- RecursiveCharacterTextSplitter
- ChromaDB vector store
- OpenAI Embeddings

---

## Retrieval Layer

Responsible for:

- Similarity search
- Top-k retrieval
- Relevance filtering
- Vector database management
- Analytics statistics

### Features

- Semantic vector retrieval
- Configurable `top_k`
- Relevance score threshold filtering
- Source extraction
- Database clearing/reset

---

## Generation Layer

Responsible for:

- Prompt construction
- Conversational retrieval
- Context-aware generation
- Streaming responses
- HyDE retrieval support

### Features

- Chat history awareness
- Context reformulation
- Streaming token generation
- Source-aware answers
- Configurable system prompts

---

# Conversational Retrieval

The assistant supports multi-turn conversational memory.

Previous user and assistant messages are passed through the pipeline and used for:

- Query reformulation
- Context-aware retrieval
- Conversational answer generation

This allows the system to maintain coherent discussions across multiple interactions instead of treating each query independently.

---

# HyDE Retrieval Mode

The application includes support for:

## Hypothetical Document Embeddings (HyDE)

Instead of retrieving directly from the original user query, the system can:

1. Generate a hypothetical answer document
2. Embed that hypothetical document
3. Retrieve semantically related chunks using the generated embedding

This often improves retrieval quality for abstract or underspecified questions.

---

# RAG Evaluation System

The application includes an integrated evaluation pipeline for real-time response analysis.

## Evaluation metrics

### Relevance Score

Measures how well the generated answer addresses the user question.

### Faithfulness Score

Measures how grounded the answer is in the retrieved context.
<!-- 
### Keyword Coverage

Measures whether expected concepts or terms appear in the retrieved context.

### Overall Score

Weighted aggregate evaluation score. -->

---

## LLM-as-a-Judge Evaluation

Evaluation is performed using LLM-based scoring pipelines.

The evaluator analyzes:

- User question
- Retrieved context
- Generated answer

and produces:

- Numerical scores
- Human-readable reasoning/explanations

---

# Prompt Engineering System

The application supports dynamic runtime system prompt configuration.

Users can modify the assistant behavior without restarting the backend.

## Prompt presets

### 🎓 Academic

Detailed, structured, formal answers.

### ✂️ Concise

Short, direct, minimal responses.

### 👧 Kids Friendly

Simple, easy-to-understand explanations.

### ↩️ Default

Balanced document Q&A assistant behavior.

---

# Frontend Application

The frontend is built with Angular and designed as a cool  AI workspace UI.

## Frontend Features

### Chat Interface

- Conversational AI chat
- Retrieval source display
- Streaming-like interaction
- Chat history support
- HyDE toggle
- Evaluation toggle

### Analytics Dashboard

Displays:

- Indexed chunk count
- Unique document sources
- Vector store information
- Active knowledge base files

### Settings Interface

Allows:

- Runtime prompt editing
- Prompt preset selection
- Persona customization

### Document Management

Users can:

- Upload documents
- View indexed sources
- Monitor ingestion state
- Clear the vector database

---

# API Architecture

The backend exposes modular REST API endpoints.

## Main Endpoints

### `/ask`

Question-answering endpoint.

Supports:

- Conversational history
- HyDE retrieval
- Evaluation mode
- Source retrieval

### `/upload`

Document ingestion endpoint.

### `/stats`

Knowledge base analytics endpoint.

### `/clear`

Clears and recreates the vector database.

### `/settings/system-prompt`

Updates the runtime system prompt dynamically.

---

# Backend Architecture

The backend follows a service-oriented modular architecture.

## Core Components

### `RAGPipeline`

Top-level orchestrator responsible for wiring all services together.

### `DocumentIngestor`

Handles loading, chunking, and storage.

### `VectorRetriever`

Handles retrieval and vector database operations.

### `ChainBuilder`

Builds LangChain LCEL chains and generation pipelines.

### `RAGEvaluator`

Performs response evaluation and reasoning generation.

---

# Technology Stack

## Backend

- FastAPI
- LangChain
- ChromaDB
- OpenAI API
- Python

## Frontend

- Angular
- TypeScript
- Standalone Components
- Responsive UI

## AI / NLP

- OpenAIEmbeddings
- ChatOpenAI
- Retrieval-Augmented Generation
- HyDE Retrieval
- LLM-as-a-Judge Evaluation

---

# Design Goals

The project was designed with focus on:

- Modular architecture
- Separation of concerns
- Extensibility
- Explainability
- Retrieval transparency
- Evaluation observability
- Modern user experience

---

# Example Capabilities

- Ask questions over uploaded PDFs
- Retrieve grounded answers with sources
- Maintain conversational context
- Evaluate answer quality in real time
- Customize assistant behavior dynamically
- Monitor vector database analytics
- Switch retrieval strategies using HyDE

---

# Project Highlights

- End-to-end RAG implementation
- Real-time evaluation pipeline
- Conversational retrieval support
- Dynamic prompt engineering system
- Modular FastAPI architecture
- Angular AI dashboard interface
- Vector search with ChromaDB
- Multi-format document ingestion
- Explainable AI response scoring

---

# Future Improvements

Potential future enhancements include:

- Hybrid retrieval (BM25 + vector search)
- Reranking pipelines
- Multi-query retrieval
- GraphRAG integration
- Authentication & multi-user support
- Persistent chat sessions
- Citation highlighting
- Agentic retrieval workflows
- Local embedding/model support
- Observability dashboards

---

# Summary

DocuMind demonstrates a complete base of AI knowledge assistant architecture combining:

- Retrieval-Augmented Generation
- Conversational AI
- Real-time evaluation
- Vector search
- Prompt engineering
- Analytics

---

# Running the Project Locally

## Run with Docker

```bash
docker compose up --build
```

Frontend:
http://localhost:4200

Backend API:
http://localhost:8000/docs


## Run in Windows

## Requirements

- Python 3.11+
- Node.js
- Angular CLI
- OpenAI API key

---

## 1. Clone the Repository

```bash
git clone https://github.com/tasosApostolou/AI_RAG-pipeline-cloud.git
# cd <project_root>
```

---

## 2. Backend Setup — FastAPI

Navigate to the backend folder:

```bash
cd fastapi
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the root `lang_bot` folder:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Run the FastAPI backend server:

```bash
uvicorn app.main:app --reload --port 8000
```

Backend available at:

```text
http://localhost:8000
```

FastAPI Swagger Docs:

```text
http://localhost:8000/docs
```

---

## 3. Frontend Setup — Angular

Open a new terminal and navigate to the Angular frontend folder:

```bash
cd document-qa-angular
```

Install frontend dependencies:

```bash
npm install
```

Run the Angular development server:

```bash
ng serve
```

Frontend available at:

```text
http://localhost:4200
```

---

## Development Workflow

Run both services simultaneously:

- FastAPI backend on `localhost:8000`
- Angular frontend on `localhost:4200`

The Angular frontend communicates with the FastAPI backend through REST API endpoints.


