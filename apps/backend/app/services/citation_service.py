from typing import Any


class CitationService:
    async def format_citation(self, document: dict[str, Any]) -> dict[str, Any]:
        return {
            "snippet": document.get("snippet", ""),
            "metadata": {
                "title": document.get("title", "Official document"),
                "source_url": document.get("source_url", ""),
                "circular_number": document.get("circular_number"),
                "department": document.get("department"),
                "date_published": document.get("date_published"),
            },
        }
