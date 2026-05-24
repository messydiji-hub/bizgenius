"""API route definitions for business analysis endpoints."""

from fastapi import APIRouter, HTTPException
from app.models.schemas import AnalysisRequest, AnalysisResponse
from app.core.engine import BizGeniusEngine

router = APIRouter(prefix="/api/v1")
engine = BizGeniusEngine()


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_business(request: AnalysisRequest):
    """Run a comprehensive business analysis."""
    try:
        result = await engine.run_analysis(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/agents")
async def list_agents():
    """List available analysis agents."""
    return {"agents": engine.list_agents()}


@router.get("/status")
async def engine_status():
    """Get engine health and status."""
    return engine.get_status()
