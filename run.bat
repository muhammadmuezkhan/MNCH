@echo off
title MNCH AI Assistant - Run Script
cls
echo ============================================
echo  MNCH AI Assistant - Educational Prototype
echo ============================================
echo.

:: Determine project directory
set "PROJECT_DIR=C:\Users\Muez-Khan\Desktop\MNCH Project\MNCH-AI-Assistant"
set "BACKEND_DIR=%PROJECT_DIR%\backend"
set "APP_DIR=%BACKEND_DIR%\app"

:: Check if we're already in the project
if not exist "%BACKEND_DIR%\app\main.py" (
    echo ERROR: Project not found at expected location.
    echo Please install or extract the project to:
    echo   %PROJECT_DIR%
    pause
    exit /b 1
)

echo Setting up MNCH AI Assistant...

:: Navigate to backend
cd "%BACKEND_DIR%"
echo 1. In backend folder...

:: Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Failed to create venv. Install Python first.
        pause
        exit /b 1
    )
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

:: Activate virtual environment
call venv\Scripts\activate.bat
echo Virtual environment activated.

:: Install dependencies
echo 2. Installing dependencies...
pip install -r requirements.txt
echo Dependencies installed (or already up to date).

:: Ensure .env exists
if not exist ".env" (
    echo Creating .env file...
    echo LLM_PROVIDER=gemini > .env
    echo GEMINI_API_KEY=YOUR_API_KEY_HERE >> .env
    echo GEMINI_MODEL=gemini-3.5-flash-lite >> .env
    echo EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2 >> .env
    echo CHROMA_PERSIST_DIRECTORY=./chroma_db >> .env
    echo BACKEND_HOST=127.0.0.1 >> .env
    echo BACKEND_PORT=8000 >> .env
    echo .env created - remember to add your real GEMINI_API_KEY!
) else (
    echo .env file already exists.
)

:: Start the backend
echo.
echo 3. Starting backend server...
echo API will be available at: http://127.0.0.1:8000
echo Docs will be available at:   http://127.0.0.1:8000/docs
echo Press Ctrl+C to stop the server.
echo.

:: Start the backend - run from backend dir so imports work
python main.py
echo.
echo Backend server stopped.

:: Offer to open frontend
set /p open_frontend="Open frontend in browser? (y/n): "
if /i "%open_frontend%"=="y" (
    start "" "%PROJECT_DIR%\frontend\index.html"
    echo Frontend opened.
)

echo.
echo Setup complete! Enjoy the MNCH AI Assistant.
echo ============================================
pause