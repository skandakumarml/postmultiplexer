from fastapi import APIRouter, HTTPException
from pydantic import ValidationError
from app.models.schemas import RepurposeRequest, RepurposeResponse
from app.core.repurpose_service import RepurposeService
from app.core.config import settings

router = APIRouter()

service = RepurposeService()


@router.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok", "provider": settings.LLM_PROVIDER}


@router.post("/repurpose", response_model=RepurposeResponse)
async def repurpose(req: RepurposeRequest):
    """
    Repurpose content for multiple platforms.

    Takes source content (blog post, transcript, description) and generates
    platform-optimized outputs for Instagram, X/Twitter, LinkedIn, YouTube, etc.
    """
    try:
        result = await service.repurpose(req)
        return result
    except ValidationError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
