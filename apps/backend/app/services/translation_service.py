from typing import Any

from app.services.bedrock_service import BedrockService
from app.services.prompt_service import PromptService


class TranslationService:
    def __init__(self):
        self.bedrock = BedrockService()
        self.prompts = PromptService()

    async def simplify_and_translate(self, prompt: str, language: str, retrieved_documents: list[dict[str, Any]]) -> str:
        document_snippets = "\n\n".join(
            [f"- {doc.get('snippet', doc.get('content', ''))}" for doc in retrieved_documents[:3]]
        )
        template_context = {
            "user_question": prompt,
            "language": language,
            "location": None,
            "retrieved_documents": document_snippets,
        }
        instruction = self.prompts.render("translation_prompt.md", template_context)
        return await self.bedrock.complete(instruction)
