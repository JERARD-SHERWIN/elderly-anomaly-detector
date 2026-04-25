#!/bin/bash
# Quick setup script for Elderly Routine Anomaly Detection

echo ""
echo "===== Elderly Routine Anomaly Detection - Django Setup ====="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    exit 1
fi

echo "[1/5] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[2/5] Activating virtual environment..."
source venv/bin/activate

echo "[3/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[4/5] Training anomaly detection model..."
python train_model.py
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to train model"
    exit 1
fi

echo "[5/5] Preparing Django application..."
python manage.py migrate

echo ""
echo "===== Setup Complete ====="
echo ""
echo "To start the development server, run:"
echo "  python manage.py runserver"
echo ""
echo "The application will be available at: http://localhost:8000"
echo ""
echo "For Power BI integration setup, see README_DJANGO_POWERBI.md"
echo ""
