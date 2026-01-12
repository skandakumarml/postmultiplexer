from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from app.api.endpoints import router as api_router
from app.core.config import settings
from app.web.templates import INDEX_HTML

app = FastAPI(title="AI Content Repurposer", version="0.1.0")

app.include_router(api_router, prefix="/api")


@app.get("/", response_class=HTMLResponse)
def home():
    """Serve the demo web UI."""
    return INDEX_HTML


@app.get("/health")
def health_root():
    return {"status": "ok", "provider": settings.LLM_PROVIDER}
