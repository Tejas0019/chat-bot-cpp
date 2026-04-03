@echo off
REM ============================================================
REM RAG AI Assistant - Startup Script for Windows
REM Launches Flask server and opens frontend
REM ============================================================

echo.
echo ========================================
echo RAG AI Assistant - Startup
echo ========================================
echo.

REM Check if Python is installed
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Python not found!
    echo Please install Python 3.8 or higher
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Python check............................... OK

REM Check if C++ executable exists
if not exist rag_engine.exe (
    echo ERROR: rag_engine.exe not found!
    echo.
    echo Please run build.bat first
    echo.
    pause
    exit /b 1
)

echo [2/4] C++ executable check....................... OK
echo.

REM Install dependencies
echo [3/4] Installing Python dependencies...
pip install -q -r requirements.txt

if %errorlevel% neq 0 (
    echo WARNING: Some dependencies may not have installed
)

echo [3/4] Installing Python dependencies............ OK
echo.

REM Start Flask server
echo [4/4] Starting Flask API server...
echo.
echo ========================================
echo Flask API Bridge is starting...
echo URL: http://localhost:5000
echo ========================================
echo.

start /min python app.py

REM Wait for server to start
timeout /t 3 /nobreak

REM Open frontend
echo Opening browser...
start index.html

echo.
echo ========================================
echo System is ready!
echo.
echo Frontend: Open index.html in your browser
echo API: http://localhost:5000
echo.
echo Logs: rag_system.log
echo ========================================
echo.
echo Press Ctrl+C to stop the Flask server
echo.
pause
