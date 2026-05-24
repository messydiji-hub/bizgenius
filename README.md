# BizGenius — AI Business Intelligence Platform

BizGenius is an AI-powered business intelligence platform that helps entrepreneurs, startups, and business analysts make data-driven decisions. It combines multi-agent AI orchestration with advanced analytics to provide market insights, financial planning, strategy optimization, and risk assessment.

## Features

- **Market Intelligence** — AI-driven market research and competitor analysis
- **Financial Planning** — Automated financial modeling and forecasting
- **Strategy Optimization** — Data-backed business strategy recommendations
- **Risk Assessment** — Comprehensive risk analysis and mitigation planning
- **Multi-Agent Orchestration** — Coordinated AI agents for complex business analysis
- **LLM Integration** — Supports Claude, MiMo, and Hermes Agent backends

## Architecture

```
bizgenius/
├── app/                    # Core application
│   ├── api/               # REST API layer
│   ├── core/              # Business intelligence engine
│   ├── agents/            # Specialized AI agents
│   ├── models/            # Data schemas and models
│   └── integrations/      # LLM provider connectors
├── docs/                   # Documentation
├── tests/                  # Test suite
├── scripts/               # Utility scripts
└── examples/              # Usage examples
```

## Quick Start

```bash
git clone https://github.com/messydiji-hub/bizgenius.git
cd bizgenius
pip install -r requirements.txt
python app/main.py
```

## Tech Stack

- Python 3.12+ for core engine and agents
- FastAPI for REST API layer
- Hermes Agent for multi-agent orchestration
- Claude API for deep business analysis
- MiMo API for high-throughput inference

## License

MIT
