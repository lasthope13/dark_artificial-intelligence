@echo off
REM Dark AI System - Remote Access with Ngrok
REM This script starts both Dark AI and Ngrok tunnel automatically

echo.
echo ===============================================================
echo  DARK AI SYSTEM - REMOTE ACCESS WITH NGROK
echo ===============================================================
echo.

REM Check if ngrok is installed
where ngrok >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Ngrok is not installed or not in PATH
    echo.
    echo Download from: https://ngrok.com/download
    echo.
    echo After installation, add ngrok to your PATH or run from ngrok folder
    pause
    exit /b 1
)

echo [1/2] Starting Dark AI System...
start "Dark AI" cmd /k python local_ai.py

timeout /t 2 /nobreak

echo [2/2] Starting Ngrok Tunnel...
echo.
echo ===============================================================
echo  NGROK TUNNEL - REMOTE ACCESS URL
echo ===============================================================
echo.
echo Copy the Forwarding URL and share it with others
echo.

ngrok http 12125

pause
