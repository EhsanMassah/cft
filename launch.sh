#!/bin/bash

# CFT Conformal Group Workspace Launcher
# This script sets up the environment and starts Jupyter Lab

echo "🚀 Starting CFT Conformal Group Workspace"
echo "========================================="

# Check if we're in the right directory
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: Please run this script from the CFT project root directory"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Error: Virtual environment not found. Please run the setup first."
    echo "Run: python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Check if packages are installed
echo "📦 Checking dependencies..."
python -c "import numpy, plotly, jupyter, ipywidgets" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Some dependencies are missing. Installing..."
    pip install -r requirements.txt
fi

# Enable jupyter widgets extension if needed
echo "🎛️ Enabling Jupyter widgets..."
jupyter nbextension enable --py widgetsnbextension --sys-prefix 2>/dev/null

# Set PYTHONPATH to include src directory
export PYTHONPATH="${PWD}/src:${PYTHONPATH}"

echo ""
echo "✅ Environment ready!"
echo ""
echo "📚 Available notebooks:"
echo "  • notebooks/conformal_group_basics.ipynb - Introduction and basic concepts"
echo "  • notebooks/parameter_exploration.ipynb - Interactive parameter manipulation"
echo ""
echo "🔬 Example scripts:"
echo "  • examples/basic_examples.py - Basic usage examples"
echo "  • test_setup.py - Verify installation"
echo ""
echo "Starting Jupyter Lab..."
echo "======================================="

# Start Jupyter Lab
jupyter lab --ip=127.0.0.1 --port=8888 --no-browser --notebook-dir=.

echo ""
echo "👋 Jupyter Lab has been stopped."
echo "Deactivating virtual environment..."
deactivate
