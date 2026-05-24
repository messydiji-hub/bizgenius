"""Pydantic schemas for API request/response validation."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
from app.models.enums import Industry, Stage, Region


class AnalysisRequest(BaseModel):
    business_name: str = Field(..., description="Name of the business")
    industry: str = Field(..., description="Industry sector")
    stage: str = Field(default="early", description="Business stage (early/growth/mature)")
    region: str = Field(default="Global", description="Target market region")
    description: str = Field(default="", description="Business description")
    additional_context: Optional[Dict[str, Any]] = None


class AnalysisResponse(BaseModel):
    business_name: str
    market_analysis: Any
    financial_analysis: Any
    strategy_recommendations: Any
    risk_assessment: Any


class AgentStatus(BaseModel):
    name: str
    status: str
    latency_ms: float
    version: str
