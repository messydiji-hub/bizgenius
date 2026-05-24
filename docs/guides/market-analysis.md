# Market Analysis Guide

## Overview

The Market Research Agent provides comprehensive market analysis using AI-powered research.

## Key Metrics

### Market Size Estimation

The agent estimates total addressable market (TAM), serviceable addressable market (SAM), and serviceable obtainable market (SOM) based on industry and region data.

### Growth Rate Analysis

Year-over-year growth projections using historical data and AI trend analysis.

### Competitive Analysis

Identifies direct and indirect competitors, their market share, strengths, and weaknesses.

## Usage

```python
from bizgenius import BizGeniusEngine

engine = BizGeniusEngine()
result = await engine.run_analysis(request)
print(result.market_analysis)
```

## Best Practices

1. Provide detailed business descriptions for better analysis
2. Specify target regions for localized insights
3. Update analysis quarterly for tracking changes
