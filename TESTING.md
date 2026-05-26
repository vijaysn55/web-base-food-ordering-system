# Testing Guide

## Unit Testing

### Frontend Testing with Jest

```bash
cd frontend
npm test
```

### Backend Testing with pytest

```bash
cd backend
pip install pytest
pytest
```

## Integration Testing

### Test API Endpoints with cURL

#### Registration
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "phone": "1234567890",
    "address": "Test Address",
    "password": "testpass123"
  }'
```

#### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

#### Get Foods
```bash
curl http://localhost:5000/api/foods
```

#### Create Order (with JWT token)
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -d '{
    "items": [
      {"food_id": 1, "quantity": 2, "price": 250}
    ],
    "total_amount": 500
  }'
```

### Testing with Postman

1. Import API collection
2. Set environment variables:
   - `base_url` = http://localhost:5000
   - `token` = JWT token from login
3. Run requests in order

## Manual Testing Checklist

### User Module
- [ ] Register new account
- [ ] Login with registered account
- [ ] Login with invalid credentials (should fail)
- [ ] View profile
- [ ] Update profile
- [ ] Logout

### Food Module
- [ ] View all foods
- [ ] Search for food
- [ ] Filter by category
- [ ] View food details

### Order Module
- [ ] Add food to cart
- [ ] Update quantity in cart
- [ ] Remove from cart
- [ ] Place order
- [ ] View order history
- [ ] View order details
- [ ] Cancel order

### Admin Module
- [ ] Login as admin
- [ ] View all orders
- [ ] Update order status
- [ ] View all users
- [ ] Add new food item
- [ ] Update food item
- [ ] Delete food item
- [ ] View dashboard statistics

## Performance Testing

### Load Testing with Apache Bench

```bash
# Test home page
ab -n 1000 -c 10 http://localhost:3000/

# Test API endpoint
ab -n 1000 -c 10 http://localhost:5000/api/foods
```

### Response Time Analysis

```bash
# Frontend bundle size
npm run build
# Check build/ directory size

# Backend query performance
python -m cProfile app.py
```

## Security Testing

### Test SQL Injection Protection
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com\" OR \"1\"=\"1",
    "password": "anything"
  }'
# Should return validation error, not access
```

### Test CORS
```bash
# Should work from http://localhost:3000
curl -H "Origin: http://localhost:3000" \
  -H "Access-Control-Request-Method: GET" \
  http://localhost:5000/api/foods

# Should fail from unauthorized origin
curl -H "Origin: http://example.com" \
  -H "Access-Control-Request-Method: GET" \
  http://localhost:5000/api/foods
```

### Test Authentication
```bash
# Should fail without token
curl http://localhost:5000/api/orders

# Should work with valid token
curl -H "Authorization: Bearer <JWT_TOKEN>" \
  http://localhost:5000/api/orders
```

## Browser Testing

### Test on Different Browsers
- [ ] Chrome
- [ ] Firefox
- [ ] Safari
- [ ] Edge

### Test Responsive Design
- [ ] Desktop (1920x1080)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)
- [ ] Large Desktop (2560x1440)

### Test Accessibility
- [ ] Keyboard navigation
- [ ] Screen reader compatibility
- [ ] Color contrast
- [ ] Form labels

## Continuous Integration

### GitHub Actions (Optional)

Create `.github/workflows/tests.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - run: pip install -r backend/requirements.txt
      - run: pytest backend/

  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-node@v2
        with:
          node-version: 14
      - run: npm install
        working-directory: frontend
      - run: npm test
        working-directory: frontend
```

## Test Coverage

### Frontend Coverage
```bash
cd frontend
npm test -- --coverage
```

### Backend Coverage
```bash
cd backend
pip install coverage
coverage run -m pytest
coverage report
```

Target Coverage: >80%
