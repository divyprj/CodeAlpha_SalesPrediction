@echo off
echo ===================================================
echo   Installing Sales Prediction Environment
echo ===================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python (3.8 or higher) and try again.
    pause
    exit /b 1
)

:: Create virtual environment
echo Creating virtual environment (.venv)...
python -m venv .venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b 1
)

:: Activate and install dependencies
echo.
echo Installing dependencies from requirements.txt...
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

echo Installing developer dependencies (pytest, black, flake8)...
pip install pytest black flake8
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install development dependencies.
    pause
    exit /b 1
)

echo.
echo ===================================================
echo   Installation completed successfully!
echo   Run "run.bat" to start the program.
echo   Run "test.bat" to execute tests.
echo ===================================================
echo.
pause
