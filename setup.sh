#!/bin/bash

# Bug Severity Prediction - Quick Setup Script
# This script automates the initial setup process

set -e  # Exit on error

echo "=========================================="
echo "Bug Severity Prediction - Quick Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

required_version="3.8"
if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then 
    echo "ERROR: Python 3.8 or higher is required"
    exit 1
fi
echo "✓ Python version check passed"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping..."
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip --quiet
echo "✓ pip upgraded"
echo ""

# Install requirements
echo "Installing dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt --quiet
echo "✓ Dependencies installed"
echo ""

# Set PYTHONPATH
echo "Setting PYTHONPATH..."
export PYTHONPATH=$PYTHONPATH:$(pwd)/experiments
echo "export PYTHONPATH=\$PYTHONPATH:$(pwd)/experiments" >> venv/bin/activate
echo "✓ PYTHONPATH configured"
echo ""

# Check GPU availability
echo "Checking GPU availability..."
python3 -c "import torch; print('GPU Available:', torch.cuda.is_available()); print('GPU Count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"
echo ""

# Create necessary directories
echo "Creating necessary directories..."
mkdir -p experiments/models/code_metrics/log
mkdir -p experiments/models/code_representation/codebert/log
echo "✓ Directories created"
echo ""

echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "To activate the environment in the future, run:"
echo "  source venv/bin/activate"
echo ""
echo "To verify the installation, try:"
echo "  cd experiments/models/code_metrics"
echo "  bash train_test.sh"
echo ""
echo "For GPU setup, refer to the README.md"
echo ""
echo "Happy coding! 🚀"
