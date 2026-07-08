@echo off
echo ===================================================
echo   Running Code Linter (Flake8)
echo ===================================================
echo.

if not exist ".venv" (
    echo [ERROR] Virtual environment (.venv) not found.
    echo Please run "install.bat" first.
    echo.
    pause
    exit /b 1
)

.venv\Scripts\flake8.exe src/ tests/ --count --select=E9,F63,F7,F82 --show-source --statistics
set SYNTAX_ERR=%errorlevel%

.venv\Scripts\flake8.exe src/ tests/ --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
set LINT_ERR=%errorlevel%

echo.
if %SYNTAX_ERR% neq 0 (
    echo [LINT STATUS] FAILED: Code contains syntax or logical errors.
) else (
    echo [LINT STATUS] PASSED: Formatting or style warnings may still apply.
)
echo ===================================================
echo.
pause
