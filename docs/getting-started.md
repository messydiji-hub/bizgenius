# Getting Started with BizGenius

## Prerequisites

- Python 3.12 or higher
- pip (Python package manager)
- Git

## Installation

```bash
# Clone the repository
git clone https://github.com/messydiji-hub/bizgenius.git
cd bizgenius

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Copy the environment template:

```bash
cp .env.example .env
```

Edit `.env` with your API keys:

- `ANTHROPIC_API_KEY` - for Claude integration
- `MIMO_API_KEY` - for MiMo integration

## Running BizGenius

### Development Mode

```bash
python app/main.py
```

The API server will start at `http://localhost:8000`

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Verify Installation

```bash
curl http://localhost:8000/health
# {"status":"healthy","service":"bizgenius"}
```

## Next Steps

- Read the [Architecture Guide](architecture.md)
- Explore the [API Reference](api-reference.md)
- Check out [Usage Examples](../examples/)
