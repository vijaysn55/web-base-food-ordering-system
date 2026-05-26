#!/bin/bash

# Food Ordering System - Quick Setup Script for Linux/macOS
# This script automates the setup process

echo "🍕 Food Ordering System - Quick Setup"
echo "===================================="
echo ""

# Check if Python is installed
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi
echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Check if Node.js is installed
echo "Checking Node.js installation..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js"
    exit 1
fi
echo "✅ Node.js found: $(node --version)"
echo ""

# Check if MySQL is installed
echo "Checking MySQL installation..."
if ! command -v mysql &> /dev/null; then
    echo "❌ MySQL not found. Please install MySQL Server"
    exit 1
fi
echo "✅ MySQL found"
echo ""

# Setup Backend
echo "Setting up Backend..."
cd backend

# Create virtual environment
echo "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if not exists
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please update .env file with your MySQL credentials"
fi

cd ..
echo "✅ Backend setup complete"
echo ""

# Setup Frontend
echo "Setting up Frontend..."
cd frontend

# Install dependencies
echo "Installing Node.js dependencies..."
npm install

cd ..
echo "✅ Frontend setup complete"
echo ""

# Database setup
echo "Setting up Database..."
read -p "Enter MySQL root password: " -s MYSQL_PASSWORD
echo ""

# Create database
mysql -u root -p$MYSQL_PASSWORD < database/schema.sql

if [ $? -eq 0 ]; then
    echo "✅ Database setup complete"
else
    echo "❌ Database setup failed"
    exit 1
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo ""
echo "1. Start Backend:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python app.py"
echo ""
echo "2. Start Frontend (in new terminal):"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "Application will be available at: http://localhost:3000"
echo ""
