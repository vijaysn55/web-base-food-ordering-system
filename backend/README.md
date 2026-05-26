# Food Ordering Backend

Backend API for the Food Ordering System built with Python Flask.

## Setup Instructions

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

3. Create MySQL database:
```bash
mysql -u root -p < database/schema.sql
```

4. Start the Flask server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication
- POST `/api/auth/register` - User registration
- POST `/api/auth/login` - User login
- GET `/api/auth/profile` - Get user profile (requires token)
- PUT `/api/auth/profile` - Update user profile (requires token)

### Foods
- GET `/api/foods` - Get all foods
- GET `/api/foods/<id>` - Get specific food
- GET `/api/foods/category/<name>` - Get foods by category
- POST `/api/foods` - Create food (admin only)
- PUT `/api/foods/<id>` - Update food (admin only)
- DELETE `/api/foods/<id>` - Delete food (admin only)

### Orders
- POST `/api/orders` - Create order (requires token)
- GET `/api/orders` - Get user orders (requires token)
- GET `/api/orders/<id>` - Get specific order (requires token)
- PUT `/api/orders/<id>/cancel` - Cancel order (requires token)

### Admin
- GET `/api/admin/orders` - Get all orders (admin only)
- PUT `/api/admin/orders/<id>` - Update order status (admin only)
- GET `/api/admin/users` - Get all users (admin only)
- GET `/api/admin/dashboard/stats` - Get dashboard stats (admin only)

## Project Structure

- `/config` - Configuration files and database connection
- `/middleware` - Authentication middleware
- `/routes` - API route handlers
- `/models` - Data models (if needed)
- `/utils` - Utility functions and validators
- `/app.py` - Main Flask application

## Database

The application uses MySQL. See `database/schema.sql` for the database schema.

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. Include the token in the `Authorization` header:
```
Authorization: Bearer <your-token>
```
