@echo off
echo ===================================================
echo   Running Unit Test Suite (Pytest)
echo ===================================================
echo.

if not exist ".venv" (
    echo [ERROR] Virtual environment (.venv) not found.
    echo Please run "install.bat" first to set up the environment.
    echo.
    pause
    exit /b 1
)

:: Set PYTHONPATH so tests can import the package
set PYTHONPATH=src

:: Run pytest
.venv\Scripts\pytest.exe tests/ %*

echo.
echo ===================================================
echo   Tests finished.
echo ===================================================
echo.
pause
