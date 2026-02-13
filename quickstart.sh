#!/bin/bash

# Quick Start Script for Phenotype Bio-Scanner
# Run this script to set up and launch the application

echo "=========================================="
echo "Phenotype Bio-Scanner - Quick Start"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Launch application
echo ""
echo "=========================================="
echo "Launching Phenotype Bio-Scanner..."
echo "Press 'q' to quit the application"
echo "=========================================="
echo ""
python main.py
