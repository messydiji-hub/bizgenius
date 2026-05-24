"""Anthropic Claude API integration for business analysis."""

import logging
from typing import Any, Dict, List, Optional
import httpx

logger = logging.getLogger(__name__)


class ClaudeClient:
    """Client for Anthropic Claude API."""

    BASE_URL = "https://api.anthropic.com/v1"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.client = httpx.AsyncClient(base_url=self.BASE_URL, timeout=60.0)

    async def analyze(self, prompt: str, system_prompt: str = "") -> str:
        """Send analysis prompt to Claude."""
        response = await self.client.post(
            "/messages",
            json={
                "model": "claude-sonnet-4",
                "system": system_prompt or "You are an expert business analyst.",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 4096,
            },
        )
        response.raise_for_status()
        return response.json()["content"][0]["text"]

    async def batch_analyze(self, prompts: List[str]) -> List[str]:
        """Run multiple analysis prompts concurrently."""
        import asyncio
        tasks = [self.analyze(p) for p in prompts]
        return await asyncio.gather(*tasks)
