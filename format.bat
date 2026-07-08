@echo off
echo ===================================================
echo   Formatting Code (Black)
echo ===================================================
echo.

if not exist ".venv" (
    echo [ERROR] Virtual environment (.venv) not found.
    echo Please run "install.bat" first.
    echo.
    pause
    exit /b 1
)

.venv\Scripts\black.exe src/ tests/ %*

echo.
echo ===================================================
echo   Formatting completed.
echo ===================================================
echo.
pause
