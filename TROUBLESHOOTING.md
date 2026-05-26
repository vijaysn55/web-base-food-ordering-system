# (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\project\.env\Scripts\Activate.ps1)
#.\venv\Scripts\python.exe app.py
# Troubleshooting Guide

## Common Issues and Solutions

### Frontend Issues

#### Issue: npm install fails
**Symptoms:** Error: `npm ERR! code ERESOLVE`
**Solutions:**
```bash
# Option 1: Use legacy peer deps
npm install --legacy-peer-deps

# Option 2: Clear npm cache
npm cache clean --force
npm install

# Option 3: Delete node_modules and reinstall
rm -rf node_modules
npm install
```

#### Issue: Port 3000 already in use
**Symptoms:** `Port 3000 is already in use`
**Solutions:**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:3000 | xargs kill -9

# Or use different port
PORT=3001 npm start
```

#### Issue: Blank page after login
**Symptoms:** Page loads but no content displayed
**Solutions:**
1. Check browser console for errors (F12 → Console)
2. Verify API is running (check Network tab)
3. Clear localStorage and refresh:
   ```javascript
   localStorage.clear()
   ```
4. Check AuthContext is properly wrapping App component

#### Issue: Cart not updating
**Symptoms:** Items added but cart count doesn't change
**Solutions:**
```javascript
// Check CartContext is provided
// In App.js, verify CartProvider wraps routes

// Test by adding console log in CartContext
console.log('Cart updated:', items);

// Clear browser cache and restart
```

#### Issue: API calls returning 404
**Symptoms:** "Network error" or 404 in Network tab
**Solutions:**
1. Verify backend is running on port 5000
2. Check API endpoint URL is correct
3. Verify CORS is enabled in backend
4. Test API directly: `http://localhost:5000/api/health`

### Backend Issues

#### Issue: MySQL connection error
**Symptoms:** `Error: Can't connect to MySQL server`
**Solutions:**
```bash
# Check MySQL is running
mysql -u root -p

# If not running:
# Windows: Start MySQL service
# macOS: brew services start mysql
# Linux: sudo systemctl start mysql

# Check credentials in .env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=food_ordering_db

# Test connection
python
>>> from config.database import get_db_connection
>>> conn = get_db_connection()
>>> print("Connected!" if conn else "Failed")
```

#### Issue: Database not found
**Symptoms:** `Error: Unknown database 'food_ordering_db'`
**Solutions:**
```sql
# Create database manually
CREATE DATABASE food_ordering_db;

# Or run schema
mysql -u root -p < database/schema.sql

# Verify tables
USE food_ordering_db;
SHOW TABLES;
```

#### Issue: JWT token errors
**Symptoms:** `Unauthorized access` or `Invalid token`
**Solutions:**
```python
# Check JWT_SECRET_KEY is set
print(app.config['JWT_SECRET_KEY'])

# Verify token format in request
# Should be: Authorization: Bearer <token>

# Clear all tokens
# Token expires after set time, user needs to re-login

# Check token expiration time (default: 1 hour)
# Change in Flask-JWT config
```

#### Issue: CORS errors
**Symptoms:** `Access to XMLHttpRequest blocked by CORS policy`
**Solutions:**
```python
# Verify CORS is configured
from flask_cors import CORS
CORS(app)

# Or specific origins
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:3000"]
    }
})

# Verify frontend is on allowed origin
# http://localhost:3000 ✅
# http://127.0.0.1:3000 ❌ (different origin)
```

#### Issue: Module import errors
**Symptoms:** `ModuleNotFoundError: No module named 'flask'`
**Solutions:**
```bash
# Verify virtual environment is activated
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Check Python path
which python  # Should show venv path
```

#### Issue: Password hashing not working
**Symptoms:** Registration fails or passwords not hashing
**Solutions:**
```bash
# Ensure werkzeug is installed
pip install werkzeug

# Verify bcrypt is available
python -c "from werkzeug.security import generate_password_hash; print('OK')"

# Update werkzeug if needed
pip install --upgrade werkzeug
```

### Database Issues

#### Issue: Tables not created
**Symptoms:** Can connect to database but tables don't exist
**Solutions:**
```sql
-- Check if tables exist
SHOW TABLES;

-- If not, run schema
-- From command line:
mysql -u root -p food_ordering_db < database/schema.sql

-- Or from MySQL prompt:
source /path/to/database/schema.sql
```

#### Issue: Data not persisting
**Symptoms:** Data saved but disappears after restart
**Solutions:**
```python
# Check if changes are committed
connection.commit()  # Must be called after INSERT/UPDATE

# Verify autocommit is enabled
connection.autocommit = True
```

#### Issue: Slow queries
**Symptoms:** API responses are slow
**Solutions:**
```sql
-- Check if indexes exist
SHOW INDEXES FROM foods;
SHOW INDEXES FROM orders;

-- Add missing indexes
CREATE INDEX idx_category ON foods(category);
CREATE INDEX idx_user_id ON orders(user_id);

-- Analyze query performance
EXPLAIN SELECT * FROM orders WHERE user_id = 1;
```

#### Issue: Foreign key constraint error
**Symptoms:** `Foreign key constraint is incorrectly formed`
**Solutions:**
```sql
-- Check foreign keys
SELECT CONSTRAINT_NAME FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE 
WHERE TABLE_NAME = 'orders' AND COLUMN_NAME = 'user_id';

-- Verify referenced table exists
SHOW TABLES;
DESCRIBE users;

-- Recreate with proper constraints
ALTER TABLE orders 
ADD CONSTRAINT fk_user 
FOREIGN KEY (user_id) REFERENCES users(user_id);
```

### Performance Issues

#### Issue: Slow page loads
**Symptoms:** Pages take >2 seconds to load
**Solutions:**
1. Check Network tab in DevTools
2. Reduce API response time
3. Implement pagination
4. Add database indexes
5. Optimize images

#### Issue: High memory usage
**Symptoms:** Browser or server becomes unresponsive
**Solutions:**
```javascript
// Frontend: Check for memory leaks
// Use Chrome DevTools → Memory tab
// Take heap snapshots and compare

// Backend: Check query results
# Limit results
SELECT * FROM orders LIMIT 100;

# Or paginate
SELECT * FROM orders LIMIT 10 OFFSET 0;
```

### Security Issues

#### Issue: Passwords stored in plain text
**Solutions:**
```python
# Always hash passwords
from utils.helpers import hash_password
hashed = hash_password(user_password)

# Verify password
from utils.helpers import verify_password
is_valid = verify_password(stored_hash, user_password)
```

#### Issue: SQL injection vulnerability
**Solutions:**
```python
# WRONG - Never do this
query = f"SELECT * FROM users WHERE email = '{email}'"

# CORRECT - Use parameterized queries
query = "SELECT * FROM users WHERE email = %s"
execute_single_query(query, (email,))
```

#### Issue: JWT token exposed
**Solutions:**
```javascript
// Store in secure localStorage
// Never expose in URLs or query params
localStorage.setItem('token', token);

// Remove on logout
localStorage.removeItem('token');

// Always use HTTPS in production
```

## Debug Checklist

- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] MySQL server is running
- [ ] Database tables are created
- [ ] .env file is configured
- [ ] Virtual environment is activated
- [ ] No console errors in DevTools
- [ ] Network requests are successful
- [ ] JWT token is valid
- [ ] CORS is configured

## Getting Help

### Check Logs

**Backend logs:**
```bash
# Flask development logs show in terminal
# For production, check log file
tail -f /var/log/flask.log
```

**Frontend logs:**
```javascript
// Browser console
F12 → Console tab

// Check Network requests
F12 → Network tab → XHR filter
```

**Database logs:**
```bash
# Check MySQL logs
tail -f /var/log/mysql/error.log  # Linux
tail -f /usr/local/var/log/mysql/error.log  # macOS
```

### Useful Commands

```bash
# Check if ports are in use
lsof -i :3000
lsof -i :5000
lsof -i :3306

# Kill process on port
kill -9 <PID>

# Check MySQL status
mysql -u root -p -e "SELECT 1"

# Test API
curl http://localhost:5000/api/health

# Check Python version
python --version

# Check Node version
node --version
```

### Contact Support

If you still can't resolve the issue:
1. Check error messages carefully
2. Review relevant README files
3. Check ARCHITECTURE.md for system design
4. Try the solution step by step
5. Isolate the problem (frontend/backend/database)
