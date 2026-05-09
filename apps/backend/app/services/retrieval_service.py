from typing import Any

from app.services.embeddings_service import EmbeddingsService
from app.services.elasticsearch_service import ElasticsearchService


class RetrievalService:
    def __init__(self):
        self.embeddings = EmbeddingsService()
        self.es_service = ElasticsearchService()

    async def search_similar_documents(self, query: str, language: str) -> list[dict[str, Any]]:
        query_vector = await self.embeddings.embed_text(query)
        return await self.es_service.search_documents(query=query, language=language, query_vector=query_vector)
