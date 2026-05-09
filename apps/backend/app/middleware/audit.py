from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.logging import logger


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        logger.info(f"Audit: {request.method} {request.url}")
        response = await call_next(request)
        logger.info(f"Audit completed: {request.method} {request.url} -> {response.status_code}")
        return response
