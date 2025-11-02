#!/bin/bash

echo "============================================"
echo "  Smart Helmet Companion App"
echo "  Starting Application..."
echo "============================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run ./setup.sh first"
    echo ""
    exit 1
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Starting Streamlit server..."
echo "Your browser will open automatically"
echo ""
echo "Press Ctrl+C to stop the server"
echo "============================================"
echo ""

streamlit run app.py