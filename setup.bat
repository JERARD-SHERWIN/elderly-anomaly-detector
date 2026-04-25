@echo off
REM Quick setup script for Elderly Routine Anomaly Detection

echo.
echo ===== Elderly Routine Anomaly Detection - Django Setup =====
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    exit /b 1
)

echo [1/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    exit /b 1
)

echo [4/5] Training anomaly detection model...
python train_model.py
if errorlevel 1 (
    echo ERROR: Failed to train model
    exit /b 1
)

echo [5/5] Preparing Django application...
python manage.py migrate

echo.
echo ===== Setup Complete =====
echo.
echo To start the development server, run:
echo   python manage.py runserver
echo.
echo The application will be available at: http://localhost:8000
echo.
echo For Power BI integration setup, see README_DJANGO_POWERBI.md
echo.
pause
