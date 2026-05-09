# Worker Rights Agent for Bengaluru Migrant Workers

A production-grade full-stack system for multilingual worker rights support in Bengaluru, India. This project is designed for migrant construction, gig, and domestic workers.

## Architecture Overview

- **Frontend**: `Next.js` + `TailwindCSS` + `shadcn/ui` for a mobile-first, WhatsApp-style conversational UI.
- **Backend**: `FastAPI` with async endpoints, JWT auth, RBAC, and middleware for logging and prompt safety.
- **AI + RAG**: Amazon Bedrock for LLM calls, Elasticsearch for vector retrieval, Jina Embeddings v5 for embeddings, and a crawler ingestion pipeline.
- **Infrastructure**: Docker, Terraform, EC2-ready deployment.
- **Security**: JWT auth, RBAC, AES-256 encryption, TLS-ready setup, audit logging, and prompt injection protection.

## Key Features

- **Multilingual Support**: Hindi, Kannada, Bengali, Odia, Tamil, Telugu, and English
- **Source-Grounded Answers**: Only uses official or trusted documents with citations
- **Safety Escalation**: Detects trafficking, violence, and other dangers
- **WhatsApp Integration**: Conversational interface design (see WHATSAPP_VOICE_INTEGRATION.md)
- **Voice Support**: Speech-to-text and text-to-speech capabilities
- **Document Ingestion**: Automated pipeline for trusted official documents

## Folder Structure

- `apps/backend/` - FastAPI backend, domain services, APIs, and integrations.
- `apps/frontend/` - Next.js mobile-first web app.
- `services/` - Shared retrieval, embeddings, translation, safety, session management.
- `infra/` - Docker and Terraform infrastructure definitions.
- `prompts/` - Agent prompt templates, safety prompts, and language templates.
- `data/` - Sample documents, ingestion seeds, test queries.

## Quick Start

1. Copy `apps/backend/.env.example` to `apps/backend/.env` and populate Bedrock/Jina credentials.
2. Copy `apps/frontend/.env.example` to `apps/frontend/.env.local`.
3. Run `docker compose up --build` from the project root.
4. Open `http://localhost:3000` for the frontend and `http://localhost:8000/healthz` for the backend.

## Authentication

A simple development token endpoint is available at `http://localhost:8000/api/v1/token`. Use username `worker` and password `test123` to get a JWT.

## API Endpoints

- `POST /api/v1/token` - Get authentication token
- `POST /api/v1/query` - Process worker questions
- `POST /api/v1/ingest` - Ingest official documents (requires auth)

## Document Ingestion

After starting the services, run the ingestion script:

```bash
docker exec -it worker-rights-agent-backend-1 python ingest_documents.py
```

Or use the API endpoint with authenticated requests.

## Deployment

See `infra/terraform/README.md` for AWS deployment instructions.

## Security

- AES-256 encryption for sensitive data
- JWT-based authentication
- RBAC middleware
- Audit logging
- Prompt injection protection

## Goals

- Answer in worker's language.
- Retrieve only from official or trusted documents.
- Cite every claim with source metadata.
- Avoid hallucinations.
- Escalate dangerous cases to humans.
- Use simple non-legal language.
- Mobile-first and WhatsApp-friendly.

## Notes

The system is intentionally scaffolded for extensibility with modules for translation, safety, citation formatting, retrieval, and escalation. All core workflows are designed around clean architecture and async Python.
