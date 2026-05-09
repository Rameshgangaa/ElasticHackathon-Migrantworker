import json
from pathlib import Path
from typing import Any

from app.services.embeddings_service import EmbeddingsService
from app.services.elasticsearch_service import ElasticsearchService


class DocumentIngestionService:
    def __init__(self, sample_path: Path | None = None):
        self.sample_path = sample_path or Path(__file__).resolve().parents[2] / ".." / ".." / "data" / "sample_documents.json"
        self.embeddings = EmbeddingsService()
        self.es = ElasticsearchService()

    async def ingest_documents(self) -> None:
        await self.es.create_index()
        source = Path(self.sample_path)
        with open(source, "r", encoding="utf-8") as stream:
            documents = json.load(stream)

        for document in documents:
            vector = await self.embeddings.embed_text(document["content"])
            payload: dict[str, Any] = {
                "title": document["title"],
                "content": document["content"],
                "language": document["language"],
                "source_url": document["source_url"],
                "circular_number": document.get("circular_number"),
                "department": document.get("department"),
                "date_published": document.get("date_published"),
                "snippet": document.get("snippet", document["content"][:250]),
                "vector": vector,
            }
            await self.es.upsert_document(document_id=document["id"], document=payload)
