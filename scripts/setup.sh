#!/bin/bash
# BizGenius setup script
set -e

echo "Setting up BizGenius..."

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Copy env template if not exists
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env from template"
fi

echo "Setup complete! Run 'python app/main.py' to start."
