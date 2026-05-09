from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List

from app.dependencies import get_current_user
from app.services.document_ingestion import DocumentIngestionService

router = APIRouter()

class DocumentPayload(BaseModel):
    id: str
    title: str
    language: str
    source_url: str
    circular_number: str | None = None
    department: str | None = None
    date_published: str | None = None
    content: str
    snippet: str | None = None

@router.post("/ingest", dependencies=[Depends(get_current_user)])
async def ingest_documents(documents: List[DocumentPayload]):
    """Ingest trusted official documents into the vector database."""
    ingestion = DocumentIngestionService()
    try:
        for doc in documents:
            payload = {
                "id": doc.id,
                "title": doc.title,
                "content": doc.content,
                "language": doc.language,
                "source_url": doc.source_url,
                "circular_number": doc.circular_number,
                "department": doc.department,
                "date_published": doc.date_published,
                "snippet": doc.snippet or doc.content[:250],
            }
            await ingestion.es.upsert_document(doc.id, payload)
        return {"message": f"Ingested {len(documents)} documents successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")
