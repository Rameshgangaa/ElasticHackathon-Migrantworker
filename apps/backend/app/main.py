from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import api_router
from app.core.logging import init_logger
from app.middleware.audit import AuditMiddleware
from app.middleware.rbac import RBACMiddleware

app = FastAPI(
    title="Worker Rights Agent API",
    description="Multilingual worker rights assistant for migrant workers in Bengaluru.",
    version="0.1.0",
)

init_logger()

app.add_middleware(AuditMiddleware)
app.add_middleware(RBACMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"]
)

app.include_router(api_router, prefix="/api")

@app.get("/healthz", tags=["Health"])
async def health_check():
    return {"status": "ok", "service": "worker-rights-agent-backend"}
