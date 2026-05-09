import httpx
from typing import Any

from app.core.config import get_settings

settings = get_settings()


class BedrockService:
    async def invoke_model(self, model_id: str, input_text: str) -> str:
        headers = {
            "Content-Type": "application/json",
            "x-api-key": settings.bedrock_api_key,
        }
        body = {
            "modelId": model_id,
            "input": input_text,
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(settings.bedrock_endpoint, headers=headers, json=body)
            response.raise_for_status()
            result = response.json()
            return result.get("output", "")

    async def complete(self, prompt: str) -> str:
        return await self.invoke_model(settings.bedrock_model, prompt)

    async def embed(self, text: str) -> list[float]:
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
            data = response.json()
            return data.get("embeddings", [[]])[0]
