@echo off
echo ============================================
echo   Smart Helmet Companion App
echo   Setup Script for Windows
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    echo Visit: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Python version:
python --version
echo.

echo Step 1: Creating virtual environment...
python -m venv venv

if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    echo Please ensure Python is installed correctly
    echo.
    pause
    exit /b 1
)

echo Virtual environment created successfully!
echo.

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated!
echo.

echo Step 3: Upgrading pip...
python -m pip install --upgrade pip --quiet
echo pip upgraded successfully!
echo.

echo Step 4: Installing dependencies...
echo This may take a few minutes...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    echo.
    pause
    exit /b 1
)

echo All dependencies installed successfully!
echo.

echo ============================================
echo   Setup Complete!
echo ============================================
echo.
echo To run the application:
echo   1. Double-click run_app.bat
echo.
echo Or manually:
echo   1. Run: venv\Scripts\activate
echo   2. Run: streamlit run app.py
echo.
echo ============================================
echo.
pause