@echo off
REM ============================================================
REM RAG AI Assistant - Build Script for Windows
REM Compiles C++ backend with proper error handling
REM ============================================================

echo.
echo ========================================
echo RAG AI Assistant - Build System
echo ========================================
echo.

REM Check if g++ is available
where g++ >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: g++ not found!
    echo.
    echo Please install MinGW or Visual C++ compiler.
    echo Download: https://www.mingw-w64.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [1/3] Compiler check............................... OK
echo.

REM Compile C++ backend
echo [2/3] Compiling main.cpp...
g++ main.cpp -o rag_engine.exe -std=c++17 -O2

if %errorlevel% neq 0 (
    echo.
    echo ERROR: Compilation failed!
    echo.
    pause
    exit /b 1
)

echo [2/3] Compiling main.cpp.......................... OK
echo.

REM Test the executable
echo [3/3] Testing executable...
rag_engine.exe "test query" >nul 2>nul

if %errorlevel% neq 0 (
    echo WARNING: Executable test failed
    echo But file was created. Check rag_engine.exe in current directory.
) else (
    echo [3/3] Testing executable........................ OK
)

echo.
echo ========================================
echo Build completed successfully!
echo.
echo Next steps:
echo 1. Python: pip install -r requirements.txt
echo 2. Run: python app.py
echo 3. Open: index.html in browser
echo ========================================
echo.
pause
