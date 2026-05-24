"""Example: Estimate startup valuation using financial analysis."""

import asyncio
from app.models.schemas import AnalysisRequest
from app.agents.financial_agent import FinancialAnalysisAgent


async def main():
    agent = FinancialAnalysisAgent()

    request = AnalysisRequest(
        business_name="AI Startup",
        industry="tech",
        stage="growth",
        region="na",
    )

    result = await agent.analyze(request)

    print(f"=== Valuation Estimate ===")
    print(f"Pre-money: ${result.valuation_estimate['pre_money']:,}")
    print(f"Post-money: ${result.valuation_estimate['post_money']:,}")
    print(f"Methodology: {result.valuation_estimate['methodology']}")
    print(f"Multiple: {result.valuation_estimate['multiple']}")

    print(f"\n=== Revenue Projections ===")
    for year, revenue in result.projected_revenue.items():
        print(f"{year}: ${revenue:,}")

    print(f"\n=== Breakeven Analysis ===")
    print(f"Time to breakeven: {result.breakeven_analysis['months_to_breakeven']} months")
    print(f"Required MRR: ${result.breakeven_analysis['breakeven_mrr']:,}")


if __name__ == "__main__":
    asyncio.run(main())
