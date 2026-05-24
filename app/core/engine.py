"""Core orchestration engine for multi-agent business analysis."""

import logging
from typing import Dict, List, Optional
from dataclasses import dataclass
from app.models.schemas import AnalysisRequest, AnalysisResponse
from app.agents.market_agent import MarketResearchAgent
from app.agents.financial_agent import FinancialAnalysisAgent
from app.agents.strategy_agent import StrategyAgent
from app.agents.risk_agent import RiskAssessmentAgent

logger = logging.getLogger(__name__)


class BizGeniusEngine:
    """Orchestrates multiple AI agents for comprehensive business analysis."""

    def __init__(self):
        self.agents = {
            "market": MarketResearchAgent(),
            "financial": FinancialAnalysisAgent(),
            "strategy": StrategyAgent(),
            "risk": RiskAssessmentAgent(),
        }

    async def run_analysis(self, request: AnalysisRequest) -> AnalysisResponse:
        """Run a full business analysis across all agents."""
        logger.info(f"Starting analysis for: {request.business_name}")

        market_data = await self.agents["market"].analyze(request)
        financial_data = await self.agents["financial"].analyze(request)
        strategy_data = await self.agents["strategy"].analyze(request, market_data)
        risk_data = await self.agents["risk"].analyze(request, financial_data)

        return AnalysisResponse(
            business_name=request.business_name,
            market_analysis=market_data,
            financial_analysis=financial_data,
            strategy_recommendations=strategy_data,
            risk_assessment=risk_data,
        )

    def list_agents(self) -> List[str]:
        return list(self.agents.keys())

    def get_status(self) -> Dict:
        total = len(self.agents)
        return {"agents_registered": total, "engine": "ready", "version": "1.0.0"}
