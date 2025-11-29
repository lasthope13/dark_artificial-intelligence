@echo off
REM Dark AI System - Complete Startup with Ngrok
title Dark AI System with Ngrok Tunnel
color 02

echo.
echo ===============================================================
echo  DARK AI SYSTEM - AUTO STARTUP WITH NGROK
echo ===============================================================
echo.

REM Check if python is installed
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not found
    pause
    exit /b 1
)

REM Check if ngrok is installed
ngrok --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNING: Ngrok not found
    echo Run: python ngrok_setup.py
    echo Then try again
    pause
    exit /b 1
)

echo [1/2] Starting Dark AI System...
start "Dark AI" cmd /k python local_ai.py

timeout /t 3 /nobreak

echo [2/2] Starting Ngrok Tunnel...
echo.
echo ===============================================================
echo  NGROK TUNNEL ACTIVE
echo ===============================================================
echo.
echo Copy the "Forwarding" URL and share with others
echo Format: https://[ID].ngrok.io
echo.

ngrok http 12125

pause
