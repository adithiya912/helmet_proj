#!/bin/bash

echo "============================================"
echo "  Smart Helmet Companion App"
echo "  Setup Script for Mac/Linux"
echo "============================================"
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null
then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    echo "Visit: https://www.python.org/downloads/"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

echo "Step 1: Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    echo "Please ensure Python 3 and venv are installed correctly"
    exit 1
fi

echo "✓ Virtual environment created successfully!"
echo ""

echo "Step 2: Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated!"
echo ""

echo "Step 3: Upgrading pip..."
pip install --upgrade pip --quiet
echo "✓ pip upgraded successfully!"
echo ""

echo "Step 4: Installing dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    echo "Please check your internet connection and try again"
    exit 1
fi

echo "✓ All dependencies installed successfully!"
echo ""

echo "============================================"
echo "  Setup Complete! ✓"
echo "============================================"
echo ""
echo "To run the application:"
echo "  1. Run: ./run_app.sh"
echo ""
echo "Or manually:"
echo "  1. Activate environment: source venv/bin/activate"
echo "  2. Run app: streamlit run app.py"
echo ""
echo "============================================"