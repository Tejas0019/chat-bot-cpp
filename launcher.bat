@echo off
REM ============================================================
REM RAG AI Assistant - Desktop Launcher
REM Easy one-click start from desktop shortcut
REM ============================================================

REM Get the script directory
cd /d "%~dp0"

REM Check if system is already running
tasklist /FI "IMAGENAME eq python.exe" 2>NUL | find /I /N "python.exe">NUL
if "%ERRORLEVEL%"=="0" (
    echo.
    echo Flask server is already running!
    echo Opening frontend...
    timeout /t 1
    start index.html
    exit /b 0
)

REM Start the system
echo.
echo Starting RAG AI Assistant...
echo.

REM Start Flask in background
start /B "RAG Server" python app.py

REM Wait for server to start
timeout /t 3 /nobreak

REM Open frontend
echo Opening frontend...
start index.html

echo.
echo ========================================
echo System started successfully!
echo Frontend: index.html
echo API: http://localhost:5000
echo ========================================
echo.
