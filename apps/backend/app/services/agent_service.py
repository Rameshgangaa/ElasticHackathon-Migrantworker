from typing import List

from app.core.config import get_settings
from app.schemas import QueryRequest, QueryResponse, Citation, SourceMetadata
from app.services.citation_service import CitationService
from app.services.elasticsearch_service import ElasticsearchService
from app.services.retrieval_service import RetrievalService
from app.services.safety_service import SafetyService
from app.services.session_service import SessionStore
from app.services.translation_service import TranslationService


settings = get_settings()


class AgentService:
    def __init__(self):
        self.retrieval = RetrievalService()
        self.safety = SafetyService()
        self.translation = TranslationService()
        self.citation = CitationService()
        self.session = SessionStore()
        self.es_service = ElasticsearchService()

    async def process_worker_question(self, payload: QueryRequest, user: str) -> QueryResponse:
        self.session.prune_expired()
        self.session.append_message(user, payload.text, role="user")

        issue = await self.safety.analyze_text(payload.text, payload.language.value)
        if issue.escalation_required:
            self.session.append_message(user, issue.human_message, role="assistant")
            return QueryResponse(
                answer=issue.human_message,
                language=payload.language,
                citations=[],
                next_steps=["Please contact our support team immediately."],
                escalation_required=True,
                contact=issue.contact_number,
            )

        await self.es_service.create_index()
        documents = await self.retrieval.search_similar_documents(payload.text, payload.language.value)

        answer = await self.translation.simplify_and_translate(
            prompt=payload.text,
            language=payload.language.value,
            retrieved_documents=documents,
        )

        citations: list[Citation] = []
        for doc in documents[:3]:
            citation_data = await self.citation.format_citation(doc)
            citations.append(Citation(**citation_data))

        self.session.append_message(user, answer, role="assistant")

        return QueryResponse(
            answer=answer,
            language=payload.language,
            citations=citations,
            next_steps=[
                "Save this response and keep the cited evidence.",
                "If your employer does not cooperate, visit the local labour office.",
            ],
            escalation_required=False,
            contact=settings.labour_office_contact,
        )
