@echo off
echo ============================================
echo   Smart Helmet Companion App
echo   Starting Application...
echo ============================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    echo.
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Starting Streamlit server...
echo Your browser will open automatically
echo.
echo Press Ctrl+C to stop the server
echo ============================================
echo.

streamlit run app.py

pause