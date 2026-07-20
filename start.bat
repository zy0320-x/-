@echo off
chcp 65001 >nul
echo ================================================
echo    Multi-Agent Roundtable Collaboration System
echo ================================================
echo.

if not exist .env (
    echo [ERROR] .env file not found. Please configure OPENAI_API_KEY first.
    echo.
    echo Copy .env.example to .env and fill in your API Key:
    echo   copy .env.example .env
    pause
    exit /b 1
)

echo [1/3] Checking Python environment...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)
echo [OK] Python environment is ready

echo.
echo [2/3] Installing dependencies...
pip install -r requirements.txt >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies. Please check network connection.
    pause
    exit /b 1
)
echo [OK] Dependencies installed

echo.
echo [3/3] Starting multi-agent roundtable dialogue...
echo ================================================
python main.py

echo.
echo ================================================
echo      Execution complete! Results saved to output/
echo ================================================
echo.
pause