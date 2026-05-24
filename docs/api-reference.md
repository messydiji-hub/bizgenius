# API Reference

## Base URL

```
http://localhost:8000/api/v1
```

## Endpoints

### Health Check

```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "service": "bizgenius"
}
```

### Analyze Business

```
POST /api/v1/analyze
```

Request Body:
```json
{
  "business_name": "TechStartup XYZ",
  "industry": "tech",
  "stage": "early",
  "region": "apac",
  "description": "AI-powered SaaS platform"
}
```

Response:
```json
{
  "business_name": "TechStartup XYZ",
  "market_analysis": {},
  "financial_analysis": {},
  "strategy_recommendations": {},
  "risk_assessment": {}
}
```

### List Agents

```
GET /api/v1/agents
```

### Engine Status

```
GET /api/v1/status
```

## Authentication

API keys are passed via the `X-API-Key` header. Configure in `.env`.
