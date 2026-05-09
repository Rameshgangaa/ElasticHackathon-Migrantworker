#!/usr/bin/env python3
"""
Document Ingestion Script for Worker Rights Agent

This script ingests trusted official documents into Elasticsearch for retrieval.
Run this after starting the Elasticsearch service.
"""

import asyncio
import json
from pathlib import Path

from app.services.document_ingestion import DocumentIngestionService


async def main():
    sample_path = Path(__file__).resolve().parents[2] / "data" / "sample_documents.json"
    ingestion = DocumentIngestionService(sample_path)
    await ingestion.ingest_documents()
    print("Document ingestion completed successfully.")


if __name__ == "__main__":
    asyncio.run(main())
