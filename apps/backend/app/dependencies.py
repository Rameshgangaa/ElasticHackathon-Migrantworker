from fastapi import Depends, Header, HTTPException
from jose import JWTError, jwt
from app.core.config import get_settings
from app.core.logging import logger

settings = get_settings()

async def get_current_user(authorization: str | None = Header(None)) -> str:
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid authentication token")
    token = authorization.split(" ", 1)[1]
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token payload")
    except JWTError as exc:
        logger.error(f"JWT decode failed: {exc}")
        raise HTTPException(status_code=401, detail="Invalid authentication token")
    return username
