"""Risk assessment agent — identifies and evaluates business risks."""

import logging
from typing import Any, Dict, List
from dataclasses import dataclass
from app.models.schemas import AnalysisRequest
from app.agents.financial_agent import FinancialData

logger = logging.getLogger(__name__)


@dataclass
class RiskData:
    overall_score: float
    risk_factors: List[Dict]
    mitigation_strategies: List[str]
    compliance_requirements: List[str]
    insurance_recommendations: List[str]


class RiskAssessmentAgent:
    """AI agent for business risk identification and mitigation."""

    async def analyze(self, request: AnalysisRequest, financial_data: FinancialData = None) -> RiskData:
        """Assess business risks and suggest mitigations."""
        logger.info(f"Risk assessment for {request.business_name}")

        return RiskData(
            overall_score=self._calculate_risk(request.stage),
            risk_factors=self._identify_risks(request.industry, request.stage),
            mitigation_strategies=[
                "Maintain 6-month cash runway at all times",
                "Diversify revenue streams across segments",
                "Implement robust data backup and recovery",
                "Regular security audits and penetration testing",
                "Build advisory board with industry experts",
            ],
            compliance_requirements=self._compliance(request.industry, request.region),
            insurance_recommendations=[
                "General liability insurance",
                "Professional liability (E&O) insurance",
                "Cyber liability insurance",
                "Directors and officers (D&O) insurance",
            ],
        )

    def _calculate_risk(self, stage: str) -> float:
        risks = {"early": 0.65, "growth": 0.45, "mature": 0.25}
        return risks.get(stage, 0.5)

    def _identify_risks(self, industry: str, stage: str) -> List[Dict]:
        return [
            {"category": "Market", "risk": "Competitor launches similar product", "impact": "High", "probability": 0.6},
            {"category": "Financial", "risk": "Running out of capital before breakeven", "impact": "Critical", "probability": 0.4},
            {"category": "Technical", "risk": "AI model accuracy below expectations", "impact": "Medium", "probability": 0.3},
            {"category": "Operational", "risk": "Key team member departure", "impact": "High", "probability": 0.35},
        ]

    def _compliance(self, industry: str, region: str) -> List[str]:
        return ["GDPR compliance for EU users", "SOC 2 Type II certification", "CCPA compliance", f"Industry-specific regulations for {industry}"]
