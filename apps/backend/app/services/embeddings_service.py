from app.core.config import get_settings
import httpx

settings = get_settings()


class EmbeddingsService:
    async def embed_text(self, text: str) -> list[float]:
        if not settings.jina_api_url:
            return []

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {settings.jina_api_key}",
        }
        body = {"data": [text]}

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(f"{settings.jina_api_url}/api/v1/embeddings", headers=headers, json=body)
            response.raise_for_status()
            payload = response.json()
            return payload.get("embeddings", [[]])[0]
