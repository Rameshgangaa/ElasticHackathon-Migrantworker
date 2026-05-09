from typing import Any
from elasticsearch import AsyncElasticsearch
from app.core.config import get_settings

settings = get_settings()


class ElasticsearchService:
    def __init__(self):
        self.client = AsyncElasticsearch(hosts=[settings.elasticsearch_hosts])
        self.index = settings.es_index

    async def create_index(self) -> None:
        exists = await self.client.indices.exists(index=self.index)
        if exists:
            return

        mapping = {
            "mappings": {
                "properties": {
                    "title": {"type": "text"},
                    "content": {"type": "text"},
                    "language": {"type": "keyword"},
                    "source_url": {"type": "keyword"},
                    "circular_number": {"type": "keyword"},
                    "department": {"type": "keyword"},
                    "date_published": {"type": "date"},
                    "vector": {"type": "dense_vector", "dims": 768},
                    "snippet": {"type": "text"},
                }
            }
        }
        await self.client.indices.create(index=self.index, body=mapping)

    async def upsert_document(self, document_id: str, document: dict[str, Any]) -> None:
        await self.client.index(index=self.index, id=document_id, document=document)

    async def search_documents(self, query: str, language: str, query_vector: list[float] | None = None, size: int = 5) -> list[dict[str, Any]]:
        if query_vector:
            body = {
                "size": size,
                "query": {
                    "script_score": {
                        "query": {
                            "bool": {
                                "must": [{"term": {"language": language}}]
                            }
                        },
                        "script": {
                            "source": "cosineSimilarity(params.query_vector, 'vector') + 1.0",
                            "params": {"query_vector": query_vector},
                        },
                    }
                }
            }
        else:
            body = {
                "size": size,
                "query": {
                    "bool": {
                        "must": [
                            {"term": {"language": language}},
                            {"match": {"content": query}},
                        ]
                    }
                }
            }

        response = await self.client.search(index=self.index, body=body)
        hits = response.get("hits", {}).get("hits", [])
        return [hit["_source"] for hit in hits]
