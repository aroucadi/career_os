@echo off
setlocal
cd /d "%~dp0"
title CareerOS 2.0 Studio Launcher

echo ======================================================================
echo  CareerOS 2.0 — 1-Click Local Studio
echo ======================================================================

where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Python was not found in your PATH.
    echo Please install Python 3.9+ from https://www.python.org/
    pause
    exit /b 1
)

python run_local.py
if %ERRORLEVEL% neq 0 (
    echo.
    echo [ERROR] CareerOS Studio exited with an error.
    pause
)
