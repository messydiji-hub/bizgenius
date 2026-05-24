"""Tests for the BizGenius orchestration engine."""

import pytest
from app.core.engine import BizGeniusEngine


@pytest.fixture
def engine():
    return BizGeniusEngine()


@pytest.mark.asyncio
async def test_engine_initialization(engine):
    assert engine is not None
    assert len(engine.agents) == 4
    assert "market" in engine.agents
    assert "financial" in engine.agents
    assert "strategy" in engine.agents
    assert "risk" in engine.agents


def test_list_agents(engine):
    agents = engine.list_agents()
    assert len(agents) == 4
    assert "market" in agents


def test_engine_status(engine):
    status = engine.get_status()
    assert status["agents_registered"] == 4
    assert status["engine"] == "ready"
