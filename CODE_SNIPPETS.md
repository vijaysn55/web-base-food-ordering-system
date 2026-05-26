# Code Snippets and Examples

## React Components

### Example: Protected Route Component
```jsx
import React, { useContext } from 'react';
import { Navigate } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';

const ProtectedRoute = ({ children, adminOnly = false }) => {
  const { isAuthenticated, isAdmin } = useContext(AuthContext);

  if (!isAuthenticated) {
    return <Navigate to="/login" />;
  }

  if (adminOnly && !isAdmin) {
    return <Navigate to="/" />;
  }

  return children;
};

export default ProtectedRoute;
```

### Example: Form Component
```jsx
import React, { useState } from 'react';

const LoginForm = ({ onSubmit }) => {
  const [formData, setFormData] = useState({
    email: '',
    password: ''
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="email"
        name="email"
        value={formData.email}
        onChange={handleChange}
        required
      />
      <input
        type="password"
        name="password"
        value={formData.password}
        onChange={handleChange}
        required
      />
      <button type="submit">Login</button>
    </form>
  );
};

export default LoginForm;
```

## Python Flask Routes

### Example: Pagination
```python
@app.route('/api/foods', methods=['GET'])
def get_foods():
    page = request.args.get('page', 1, type=int)
    per_page = 10
    offset = (page - 1) * per_page
    
    foods = execute_query(
        "SELECT * FROM foods LIMIT %s OFFSET %s",
        (per_page, offset),
        fetch=True
    )
    
    return jsonify(foods)
```

### Example: Error Handling
```python
@app.errorhandler(Exception)
def handle_error(e):
    error_message = str(e)
    status_code = 500
    
    if isinstance(e, ValueError):
        status_code = 400
    elif isinstance(e, KeyError):
        status_code = 400
    
    return jsonify({
        'error': error_message,
        'status_code': status_code
    }), status_code
```

### Example: Middleware for Logging
```python
from functools import wraps
import logging

logger = logging.getLogger(__name__)

def log_request(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        logger.info(f"Request: {request.method} {request.path}")
        result = f(*args, **kwargs)
        logger.info(f"Response: {result}")
        return result
    return decorated

@app.route('/api/foods', methods=['GET'])
@log_request
def get_foods():
    # Route logic
    pass
```

## MySQL Queries

### Example: Complex Join Query
```sql
SELECT 
    o.order_id,
    u.name,
    u.email,
    o.total_amount,
    o.status,
    o.order_date,
    COUNT(oi.item_id) as item_count,
    GROUP_CONCAT(f.name SEPARATOR ', ') as foods
FROM orders o
JOIN users u ON o.user_id = u.user_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN foods f ON oi.food_id = f.food_id
WHERE o.order_date BETWEEN DATE_SUB(NOW(), INTERVAL 30 DAY) AND NOW()
GROUP BY o.order_id
ORDER BY o.order_date DESC;
```

### Example: Aggregation Query
```sql
SELECT 
    MONTH(order_date) as month,
    COUNT(*) as total_orders,
    SUM(total_amount) as revenue,
    AVG(total_amount) as avg_order_value,
    MAX(total_amount) as max_order
FROM orders
WHERE YEAR(order_date) = 2024
GROUP BY MONTH(order_date)
ORDER BY month;
```

## API Testing Examples

### cURL Examples

#### Create Order
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "items": [
      {
        "food_id": 1,
        "quantity": 2,
        "price": 250.00
      }
    ],
    "total_amount": 500.00
  }'
```

#### Update User Profile
```bash
curl -X PUT http://localhost:5000/api/auth/profile \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{
    "name": "John Updated",
    "phone": "9876543210",
    "address": "New Address, City"
  }'
```

### Python Requests Examples

```python
import requests
import json

BASE_URL = "http://localhost:5000/api"

# Register
response = requests.post(f"{BASE_URL}/auth/register", json={
    "name": "Test User",
    "email": "test@example.com",
    "phone": "1234567890",
    "address": "Test Address",
    "password": "password123"
})

token = response.json()['token']

# Get Foods
headers = {"Authorization": f"Bearer {token}"}
foods = requests.get(f"{BASE_URL}/foods", headers=headers)
print(foods.json())

# Create Order
order_data = {
    "items": [
        {"food_id": 1, "quantity": 2, "price": 250}
    ],
    "total_amount": 500
}
order = requests.post(f"{BASE_URL}/orders", json=order_data, headers=headers)
print(order.json())
```

## CSS Examples

### Responsive Grid
```css
.grid-container {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 20px;
    padding: 20px;
}

@media (max-width: 768px) {
    .grid-container {
        grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
        gap: 15px;
    }
}
```

### Responsive Typography
```css
body {
    font-size: 16px;
    line-height: 1.6;
}

h1 {
    font-size: 36px;
}

@media (max-width: 768px) {
    body {
        font-size: 14px;
    }
    
    h1 {
        font-size: 28px;
    }
}
```

### Animation
```css
@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateX(-20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

.card {
    animation: slideIn 0.3s ease-in-out;
}
```

## Environment Configuration

### Development .env
```
FLASK_ENV=development
DEBUG=True
SECRET_KEY=dev-secret-123
JWT_SECRET_KEY=jwt-secret-123
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DATABASE=food_ordering_db
MYSQL_PORT=3306
```

### Production .env
```
FLASK_ENV=production
DEBUG=False
SECRET_KEY=your-production-secret-key
JWT_SECRET_KEY=your-production-jwt-secret
MYSQL_HOST=your-database-host
MYSQL_USER=db_user
MYSQL_PASSWORD=secure_password
MYSQL_DATABASE=food_ordering_db
MYSQL_PORT=3306
```

## Debugging Tips

### Frontend Debugging
```javascript
// Add debug logging
console.log('Component rendered', props);

// React DevTools
// Install React DevTools browser extension

// Check API calls in Network tab
// Open Developer Tools → Network → XHR filter
```

### Backend Debugging
```python
# Add logging
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug(f"User data: {user}")

# Use pdb debugger
import pdb; pdb.set_trace()

# Flask debug mode
app.run(debug=True)
```

### Database Debugging
```sql
-- Check slow queries
SELECT * FROM mysql.slow_log;

-- Check table structure
DESCRIBE users;

-- Check indexes
SHOW INDEXES FROM users;
```
