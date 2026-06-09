@echo off
title World Cup Agent
echo.
echo ========================================
echo       World Cup Data Agent
echo ========================================
echo.
cd /d "%~dp0"

if not exist "backend\.env" (
    echo [WARN] Creating backend\.env from template...
    copy "backend\.env.example" "backend\.env" >nul 2>&1
)

echo [1/2] Starting backend on port 8000...
start "Backend" /D "%~dp0backend" python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

echo [2/2] Starting frontend on port 5173...
start "Frontend" /D "%~dp0frontend" cmd /c "npm run dev"

echo.
echo   Backend  : http://localhost:8000/docs
echo   Frontend : http://localhost:5173
echo.
pause
@echo off
title 2026 World Cup Data Agent
chcp 65001 >nul
echo.
echo ========================================
echo    2026 FIFA World Cup Data Agent
echo ========================================
echo.
cd /d "%~dp0"

if not exist "backend\.env" (
    echo [WARN] Creating backend\.env from template...
    echo [INFO] Please edit backend\.env and set your OPENAI_API_KEY
    copy "backend\.env.example" "backend\.env" >nul 2>&1
)

rem Try to activate virtual environment if it exists
if exist "backend\venv\Scripts\activate.bat" (
    call "backend\venv\Scripts\activate.bat"
) else if exist "backend\.venv\Scripts\activate.bat" (
    call "backend\.venv\Scripts\activate.bat"
)

echo [1/2] Starting backend on http://localhost:8000 ...
start "Backend" /D "%~dp0backend" python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

echo [2/2] Starting frontend on http://localhost:5173 ...
start "Frontend" /D "%~dp0frontend" cmd /c "npm run dev 2>&1"

echo.
echo   Backend  : http://localhost:8000/docs
echo   Frontend : http://localhost:5173
echo.
pause
