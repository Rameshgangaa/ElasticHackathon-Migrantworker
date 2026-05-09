from pydantic import BaseModel


class SafetyResult(BaseModel):
    escalation_required: bool
    human_message: str
    contact_number: str | None = None


class SafetyService:
    async def analyze_text(self, text: str, language: str) -> SafetyResult:
        # Placeholder safety classifier; extend with model-based or rule-based detection
        lowered = text.lower()
        danger_terms = ["trafficking", "violence", "passport", "suicide", "child labour", "debt bondage"]
        for term in danger_terms:
            if term in lowered:
                return SafetyResult(
                    escalation_required=True,
                    human_message=(
                        "This looks like a serious safety issue. A human should review this immediately. "
                        "Please contact our emergency worker support line."
                    ),
                    contact_number="+91-80-XXXX-XXXX",
                )
        return SafetyResult(escalation_required=False, human_message="No urgent safety signal detected.")
