# End-to-End RAG Pipeline System with LLMOps

An end-to-end Retrieval-Augmented Generation (RAG) system covering the complete lifecycle from document ingestion and semantic retrieval to LLMOps, containerization, and cloud deployment.

The project combines a **PydanticAI RAG agent**, **LanceDB vector database**, **FastAPI backend**, **Streamlit frontend**, and **MLflow LLMOps service** in a decoupled multi-service architecture orchestrated with Docker Compose and deployed to Microsoft Azure.

## Architecture

The RAG pipeline follows:

PDF Documents
→ Text Extraction
→ Cohere Embeddings
→ LanceDB Vector Store
→ Semantic Search & Top-K Retrieval
→ PydanticAI Agent
→ LLM via OpenRouter
→ Structured RAG Response
→ FastAPI
→ Streamlit

The LLMOps layer adds:

Prompt Management & Versioning
→ Experiment Tracing
→ Request Metrics & Observability
→ Evaluation Datasets
→ RAG Evaluation
→ LLM-as-a-Judge

The system is then operationalized through:

Docker
→ Docker Compose
→ Multi-Service Architecture
→ Azure Container Registry
→ Azure Container Apps / App Service

## Core Concepts

### RAG & Retrieval

- PDF ingestion and text extraction with PyPDF
- Document embeddings with Cohere
- Vector storage with LanceDB
- Semantic similarity search
- Top-K document retrieval
- Retrieval-Augmented Generation
- Structured RAG responses with PydanticAI
- LLM integration through OpenRouter

### Application Layer

- FastAPI REST API for RAG queries
- Streamlit frontend
- Backend/frontend API communication
- Independent frontend, backend, and LLMOps services

### LLMOps

- MLflow prompt registration and versioning
- Dynamic prompt templates
- Experiment and request tracing
- Retriever and generation tracing
- Request metrics and observability
- Evaluation datasets
- Offline RAG evaluation
- MLflow GenAI scorers
- LLM-as-a-Judge evaluation
- Trace-level evaluation rationales

### Infrastructure & Deployment

- Separate Docker images for backend and frontend
- MLflow as an independent container
- Docker Compose service orchestration
- Inter-container networking
- Docker volumes and persistent data
- Multi-platform Docker builds with Buildx
- Azure Container Registry (ACR)
- Azure Container Apps
- Azure App Service
- Azure persistent storage considerations

## System Services

The application consists of three independently running services:

**Backend** — FastAPI, PydanticAI, LanceDB, Cohere embeddings, OpenRouter, and the RAG pipeline.

**Frontend** — Streamlit interface for querying the RAG system and displaying generated answers and sources.

**LLMOps** — MLflow service for prompt management, tracing, metrics, experiments, and evaluation.

Docker Compose connects these services locally while keeping each component independently deployable.

## Tech Stack

| Area | Technology |
|---|---|
| RAG / Agent Framework | PydanticAI |
| Vector Database | LanceDB |
| Embeddings | Cohere |
| LLM Gateway | OpenRouter |
| Backend API | FastAPI / Uvicorn |
| Frontend | Streamlit |
| LLMOps | MLflow |
| Package Management | uv |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Container Registry | Azure Container Registry |
| Cloud | Microsoft Azure |

## Deployment

The containerized system is deployed to Azure with:

- **Azure Container Registry** for backend and frontend images
- **Azure Container Apps** for the FastAPI backend and MLflow
- **Azure App Service** for the Streamlit frontend
- Persistent storage/file shares where required

