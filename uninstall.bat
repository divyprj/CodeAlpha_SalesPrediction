@echo off
echo ===================================================
echo   Uninstalling Sales Prediction Environment
echo ===================================================
echo.

if not exist ".venv" (
    echo Virtual environment (.venv) does not exist. Nothing to remove.
    echo.
    pause
    exit /b 0
)

echo Removing virtual environment (.venv)...
rmdir /s /q .venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to remove virtual environment folder.
    echo Make sure no terminals or IDEs are using the virtual environment.
    pause
    exit /b 1
)

echo.
echo ===================================================
echo   Uninstallation completed successfully!
echo ===================================================
echo.
pause
