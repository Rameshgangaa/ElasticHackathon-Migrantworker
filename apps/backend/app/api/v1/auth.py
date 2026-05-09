from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.core.security import create_access_token, verify_password

router = APIRouter()

class TokenRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# Example user store for hackathon development.
USER_STORE = {
    "worker": {
        "username": "worker",
        "password": "$2b$12$eLqT8kr9pZUp3bXL7u1kxeLMQhVGVxS95cOasI7w0nE8sY1jBNt5K"  # password: test123
    }
}

@router.post("/token", response_model=TokenResponse)
async def token(payload: TokenRequest):
    user = USER_STORE.get(payload.username)
    if not user or not verify_password(payload.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    access_token = create_access_token(subject=payload.username)
    return TokenResponse(access_token=access_token)
