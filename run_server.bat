@echo off
REM Missing Person Finder - Server Start (Windows)

echo.
echo ========================================
echo Missing Person Finder - Server Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed
    pause
    exit /b 1
)

echo Python found!
echo.

REM Create required folders
echo Creating required folders...
if not exist "static\uploads" mkdir static\uploads
if not exist "static\database_images" mkdir static\database_images

echo.
echo ========================================
echo Installing dependencies...
echo ========================================
echo.

pip install flask flask-cors keras-facenet pillow numpy

echo.
echo ========================================
echo Starting Flask Server...
echo ========================================
echo.
echo Server will run at: http://localhost:5000
echo.
echo To find your local IP, run in Command Prompt:
echo   ipconfig
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py
pause
