"""Tests for individual business analysis agents."""

import pytest
from app.agents.market_agent import MarketResearchAgent
from app.agents.financial_agent import FinancialAnalysisAgent
from app.agents.strategy_agent import StrategyAgent
from app.agents.risk_agent import RiskAssessmentAgent
from app.models.schemas import AnalysisRequest


@pytest.fixture
def sample_request():
    return AnalysisRequest(
        business_name="TestCorp",
        industry="tech",
        stage="early",
        region="apac",
    )


def test_market_agent_initialization():
    agent = MarketResearchAgent()
    assert agent is not None


@pytest.mark.asyncio
async def test_financial_agent_analysis(sample_request):
    agent = FinancialAnalysisAgent()
    result = await agent.analyze(sample_request)
    assert result.projected_revenue is not None
    assert result.valuation_estimate is not None


def test_strategy_agent_methods():
    agent = StrategyAgent()
    gtm = agent._gtm_strategy("tech", "apac")
    assert "channels" in gtm
    assert "pricing" in gtm


def test_risk_agent_risk_factors():
    agent = RiskAssessmentAgent()
    risks = agent._identify_risks("tech", "early")
    assert len(risks) > 0
    assert all("category" in r for r in risks)
