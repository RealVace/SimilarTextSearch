@echo off
TITLE SimiliarTextSearch Launcher

cd /d "%~dp0"

python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo ERROR: You dont have python.
    pause
    exit
)

start "" "http://127.0.0.1:5000" 2>nul

python app.py

pause