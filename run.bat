@echo off
echo ===================================================
echo   Starting Sales Prediction Program
echo ===================================================
echo.

if not exist ".venv" (
    echo [ERROR] Virtual environment (.venv) not found.
    echo Please run "install.bat" first to set up the environment.
    echo.
    pause
    exit /b 1
)

:: Set PYTHONPATH to src directory so imports resolve correctly
set PYTHONPATH=src

:: Run python pipeline script within virtual environment
.venv\Scripts\python.exe src\sales_prediction\main.py %*

echo.
echo ===================================================
echo   Program finished.
echo ===================================================
echo.
pause
