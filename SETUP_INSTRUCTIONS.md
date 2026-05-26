## Setup and Execution Instructions

This guide provides step-by-step instructions to set up and run the Food Ordering System.

### Prerequisites

Before starting, ensure you have installed:
- **Node.js** (v14.0 or higher) - Download from https://nodejs.org
- **Python** (v3.8 or higher) - Download from https://www.python.org
- **MySQL Server** (v8.0 or higher) - Download from https://dev.mysql.com/downloads/mysql/
- **Git** (optional) - Download from https://git-scm.com

### System Requirements
- RAM: 4GB minimum, 8GB recommended
- Storage: 500MB free space
- OS: Windows, macOS, or Linux

---

## 📦 Installation Guide

### Step 1: Database Setup

#### Option A: Using MySQL Command Line

1. Open MySQL Command Line or MySQL Workbench
2. Run the following command:
```sql
mysql -u root -p < /path/to/database/schema.sql
```

#### Option B: Using MySQL Workbench

1. Open MySQL Workbench
2. Go to File → Open SQL Script
3. Select `database/schema.sql`
4. Click Execute
5. Database will be created with sample data

#### Option C: Manual Setup

1. Create database:
```sql
CREATE DATABASE IF NOT EXISTS food_ordering_db;
USE food_ordering_db;
```

2. Copy and execute content from `database/schema.sql` in MySQL

**Verify Installation:**
```sql
SHOW TABLES;
```
You should see 5 tables created.

---

### Step 2: Backend Setup (Flask)

#### Navigate to Backend Directory
```bash
cd backend
```

#### Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Configure Environment Variables
1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` file and set your MySQL credentials:
```
FLASK_ENV=development
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=food_ordering_db
MYSQL_PORT=3306
```

#### Run the Flask Server
```bash
python app.py
```

**Expected Output:**
```
* Running on http://127.0.0.1:5000
* WARNING: This is a development server.
```

✅ Backend is running on `http://localhost:5000`

---

### Step 3: Frontend Setup (React)

#### Navigate to Frontend Directory
```bash
cd frontend
```

#### Install NPM Dependencies
```bash
npm install
```

This will install all required packages listed in `package.json`.

#### Start Development Server
```bash
npm start
```

**Expected Output:**
```
Compiled successfully!

You can now view food-ordering-frontend in the browser.
Local:            http://localhost:3000
```

✅ Frontend is running on `http://localhost:3000`

---

## 🎯 Testing the Application

### Access the Application
1. Open your browser
2. Go to `http://localhost:3000`

### Test User Registration
1. Click "Register" button
2. Fill in the registration form:
   - Name: Your Name
   - Email: test@example.com
   - Phone: 1234567890
   - Address: Your Address
   - Password: password123

### Test User Login
1. Click "Login" button
2. Use credentials:
   - Email: `user@example.com`
   - Password: `password123`

### Test Admin Login
1. Click "Login" button
2. Use admin credentials:
   - Email: `admin@example.com`
   - Password: `admin123`

### Test Ordering Flow
1. Click "Menu"
2. Search or filter foods
3. Click "Add to Cart"
4. Click "Cart" to view
5. Click "Place Order"
6. Order confirmation will be displayed

---

## 🛠️ Common Issues and Solutions

### Issue: MySQL Connection Error
**Error:** `Can't connect to MySQL server`
**Solution:**
1. Ensure MySQL server is running
2. Check username and password in `.env`
3. Verify database is created:
   ```sql
   SHOW DATABASES;
   ```

### Issue: Port Already in Use
**Error:** `Address already in use`
**Solution:**
```bash
# For backend (change port in app.py or kill process)
# For frontend (change port in package.json)
PORT=3001 npm start
```

### Issue: CORS Error
**Error:** `Access to XMLHttpRequest has been blocked by CORS policy`
**Solution:**
1. Ensure backend is running
2. Ensure frontend is on `http://localhost:3000`
3. Backend should be on `http://localhost:5000`

### Issue: Module Not Found
**Frontend:**
```bash
rm -rf node_modules
npm install
npm start
```

**Backend:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue: Password Hashing Error
**Solution:** Ensure `werkzeug` is installed:
```bash
pip install werkzeug --upgrade
```

---

## 📋 Verification Checklist

- [ ] MySQL Server is running
- [ ] Database `food_ordering_db` is created
- [ ] Backend `.env` file is configured
- [ ] Backend is running on `http://localhost:5000`
- [ ] Frontend is running on `http://localhost:3000`
- [ ] Can access `http://localhost:3000` in browser
- [ ] Can login with user account
- [ ] Can login with admin account
- [ ] Can add items to cart
- [ ] Can place order

---

## 🔄 Development Workflow

### Making Changes

**Frontend Changes:**
1. Edit React files in `frontend/src/`
2. Changes automatically reload (hot reload enabled)
3. Check browser console for errors

**Backend Changes:**
1. Edit Python files in `backend/routes/` or other directories
2. Stop Flask server (Ctrl+C)
3. Start Flask server again
4. Reload API calls from frontend

**Database Changes:**
1. Export data if needed
2. Run new SQL queries
3. Or re-run schema.sql to reset

---

## 📦 Deployment (Optional)

### Frontend Deployment
```bash
cd frontend
npm run build
```
This creates optimized build in `frontend/build/` directory.

### Backend Deployment
1. Use production config
2. Set `FLASK_ENV=production`
3. Use production WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 app:app
```

---

## 📞 Need Help?

Refer to these files for more information:
- **Frontend Issues**: See `frontend/README.md`
- **Backend Issues**: See `backend/README.md`
- **Database Issues**: See `database/README.md`

---

## ✅ You're All Set!

Your Food Ordering System is now ready to use! 🎉

Start with:
1. Open `http://localhost:3000` in your browser
2. Register or login with demo credentials
3. Browse the menu and place an order
4. Go to admin dashboard to manage orders

Happy Ordering! 🍕🍔🍜
