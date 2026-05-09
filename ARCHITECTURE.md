# Worker Rights Agent Architecture

## Overview

This project is a multilingual worker rights assistant for Bengaluru migrant construction, gig, and domestic workers. It is designed to provide safe, trusted, and source-grounded guidance in Hindi, Kannada, Bengali, Odia, Tamil, Telugu, and English.

## System Components

- `apps/backend/`: FastAPI backend services and APIs.
- `apps/frontend/`: Next.js mobile-first conversational UI.
- `infra/`: Terraform starter for AWS deployment and EC2 orchestration.
- `prompts/`: Prompt templates for Bedrock, safety, translation, and citation.
- `data/`: Sample document seeds and multilingual queries.
- `services/`: Shared service modules for pipelines and tooling.

## Architecture Layers

### 1. Presentation Layer

- `apps/frontend/`
- Mobile-first chat interface with simple messages and action cards.
- WhatsApp-friendly design: short text, clear buttons, reply bubbles.
- Uses `NEXT_PUBLIC_API_URL` to call `backend`.

### 2. API Layer

- `apps/backend/app/api/v1/endpoints.py`
- `apps/backend/app/api/v1/auth.py`
- `apps/backend/app/main.py`
- FastAPI exposes `/api/v1/query` and `/api/v1/token`.
- Authentication via JWT and basic RBAC middleware.
- Audit middleware logs every request.

### 3. Orchestration Layer

- `apps/backend/app/services/agent_service.py`
- Orchestrates safety checks, retrieval, translation, citation formatting, and escalation.
- Applies safe path policies before answering.
- Uses metadata-rich citations from official documents.

### 4. Retrieval & RAG Layer

- `apps/backend/app/services/retrieval_service.py`
- `apps/backend/app/services/embeddings_service.py`
- `apps/backend/app/services/elasticsearch_service.py`
- Hybrid retrieval using embeddings and keyword matching.
- Document metadata includes source URL, department, circular number, and publication date.
- Only trusted documents are indexed.

### 5. AI Layer

- `apps/backend/app/services/bedrock_service.py`
- `apps/backend/app/services/translation_service.py`
- `apps/backend/app/services/prompt_service.py`
- Uses Amazon Bedrock for localized response generation, simplification, and translation.
- Language-aware prompt templates ensure answers remain in worker's language.

### 6. Safety & Escalation

- `apps/backend/app/services/safety_service.py`
- Detects trafficking, violence, passport confiscation, suicidal intent, child labour.
- Escalates dangerous cases to human review.
- Returns safe fallback guidance when needed.

### 7. Ingestion & Indexing

- `apps/backend/app/services/document_ingestion.py`
- `data/sample_documents.json`
- Ingests trusted official documents into Elasticsearch.
- Uses embeddings to support vector retrieval and citation relevance.

## Data Flow

1. Worker sends a question in their language.
2. Frontend posts to `/api/v1/query` with `text`, `language`, and optional `location`.
3. Backend authenticates user and audits the request.
4. `AgentService` checks safety first.
5. If safe, retrieval finds official document chunks.
6. Translation service uses Bedrock to simplify and answer in the same language.
7. Citation engine attaches metadata to each claim.
8. Response includes next steps and labour office contact information.

## Security

- JWT-based auth for API access.
- RBAC middleware placeholder for role checks.
- Audit logging for traceability.
- Prompt injection protection via controlled prompt templates.
- Environment variables for secrets.

## Deployment

- `Dockerfile` for backend and frontend.
- `docker-compose.yml` for local development.
- `infra/terraform/main.tf` for AWS EC2 starter deployment.
- `README.md` contains local development and deployment instructions.
