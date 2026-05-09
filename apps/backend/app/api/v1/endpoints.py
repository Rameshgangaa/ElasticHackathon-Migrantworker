from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.dependencies import get_current_user
from app.schemas import QueryRequest, QueryResponse
from app.services.agent_service import AgentService

router = APIRouter()
service = AgentService()

@router.post("/query", response_model=QueryResponse)
async def handle_query(payload: QueryRequest, user: str = Depends(get_current_user)):
    """Handle worker questions with multilingual retrieval and answer generation."""
    result = await service.process_worker_question(payload, user)
    if result is None:
        raise HTTPException(status_code=503, detail="Unable to generate response at this time")
    return result
