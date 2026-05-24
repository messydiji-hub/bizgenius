"""Basic example: Run a full business analysis."""

import asyncio
from app.core.engine import BizGeniusEngine
from app.models.schemas import AnalysisRequest


async def main():
    engine = BizGeniusEngine()

    request = AnalysisRequest(
        business_name="CloudSaaS Pro",
        industry="tech",
        stage="early",
        region="apac",
        description="AI-powered cloud management platform for SMEs",
    )

    print(f"Analyzing: {request.business_name}")
    result = await engine.run_analysis(request)

    print(f"\nMarket Analysis: {result.market_analysis.market_size}B USD market")
    print(f"Growth Rate: {result.market_analysis.growth_rate}%")
    print(f"Risk Score: {result.risk_assessment.overall_score}")
    print(f"Recommendations: {len(result.strategy_recommendations.growth_strategies)} strategies")


if __name__ == "__main__":
    asyncio.run(main())
