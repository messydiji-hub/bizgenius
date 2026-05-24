"""Business planning and forecasting module."""

from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class BusinessPlan:
    name: str
    vision: str
    mission: str
    objectives: List[Dict]
    milestones: List[Dict]
    resource_allocation: Dict
    timeline: Dict
    kpis: List[str]


class BusinessPlanner:
    """Generates structured business plans and forecasts."""

    def create_plan(self, industry: str, stage: str = "early") -> BusinessPlan:
        """Generate a business plan based on industry and stage."""
        plan = BusinessPlan(
            name=f"{industry.title()} Venture",
            vision=f"To become a leading {industry} company",
            mission=f"Deliver innovative {industry} solutions",
            objectives=self._generate_objectives(industry, stage),
            milestones=self._generate_milestones(stage),
            resource_allocation=self._allocate_resources(stage),
            timeline=self._create_timeline(stage),
            kpis=self._get_kpis(industry),
        )
        return plan

    def _generate_objectives(self, industry: str, stage: str) -> List[Dict]:
        return [
            {"quarter": "Q1", "objective": f"Market validation in {industry}", "metric": "50 customer interviews"},
            {"quarter": "Q2", "objective": "MVP launch", "metric": "100 active users"},
            {"quarter": "Q3", "objective": "Revenue generation", "metric": "$10k MRR"},
        ]

    def _generate_milestones(self, stage: str) -> List[Dict]:
        milestones = {
            "early": [
                {"month": 1, "event": "Product concept validated"},
                {"month": 3, "event": "Beta launch"},
                {"month": 6, "event": "First 100 customers"},
            ],
            "growth": [
                {"month": 1, "event": "Series A closed"},
                {"month": 4, "event": "Team expanded to 20"},
                {"month": 8, "event": "10x revenue growth"},
            ],
        }
        return milestones.get(stage, milestones["early"])

    def _allocate_resources(self, stage: str) -> Dict:
        return {
            "engineering": 40,
            "sales_marketing": 30,
            "operations": 20,
            "admin": 10,
        }

    def _create_timeline(self, stage: str) -> Dict:
        return {"horizon": "12 months", "phases": 4, "review_cycle": "monthly"}

    def _get_kpis(self, industry: str) -> List[str]:
        return ["MRR", "CAC", "LTV", "Churn Rate", "NPS", "Gross Margin"]
