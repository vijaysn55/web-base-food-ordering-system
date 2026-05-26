@echo off
REM Food Ordering System - Quick Setup Script for Windows
REM This script automates the setup process

echo.
echo ====================================
echo    Food Ordering System - Setup
echo ====================================
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo √ Python found
echo.

REM Check if Node.js is installed
echo Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo X Node.js not found. Please install Node.js
    pause
    exit /b 1
)
echo √ Node.js found
echo.

REM Setup Backend
echo Setting up Backend...
cd backend

REM Create virtual environment
echo Creating Python virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Create .env file if not exists
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo ! Please update .env file with your MySQL credentials
)

cd ..
echo √ Backend setup complete
echo.

REM Setup Frontend
echo Setting up Frontend...
cd frontend

REM Install dependencies
echo Installing Node.js dependencies...
call npm install

cd ..
echo √ Frontend setup complete
echo.

REM Database setup
echo Setting up Database...
echo Please make sure MySQL server is running.
echo.
pause /prompt "Press any key to continue..."

cd database
mysql -u root -p < schema.sql
cd ..

echo √ Database setup complete
echo.

echo.
echo !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
echo   Setup Complete!
echo !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
echo.
echo To start the application:
echo.
echo 1. Start Backend (Command Prompt 1):
echo    cd backend
echo    venv\Scripts\activate
echo    python app.py
echo.
echo 2. Start Frontend (Command Prompt 2):
echo    cd frontend
echo    npm start
echo.
echo Application will be available at: http://localhost:3000
echo.
pause
