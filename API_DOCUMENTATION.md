# API Documentation

Complete REST API documentation for the Food Ordering System.

## Base URL
```
http://localhost:5000/api
```

## Authentication
All protected endpoints require JWT token in Authorization header:
```
Authorization: Bearer <JWT_TOKEN>
```

---

## Authentication Endpoints

### 1. Register User
**Endpoint:** `POST /auth/register`
**Auth Required:** No
**Description:** Create a new user account

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "1234567890",
  "address": "123 Main Street, City",
  "password": "password123"
}
```

**Response (201):**
```json
{
  "message": "Registration successful",
  "token": "eyJhbGc...",
  "user": {
    "user_id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "address": "123 Main Street, City",
    "role": "user"
  }
}
```

**Error Response (400):**
```json
{
  "message": "Email already registered"
}
```

---

### 2. Login User
**Endpoint:** `POST /auth/login`
**Auth Required:** No
**Description:** Authenticate user and get JWT token

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Response (200):**
```json
{
  "message": "Login successful",
  "token": "eyJhbGc...",
  "user": {
    "user_id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "address": "123 Main Street, City",
    "role": "user"
  }
}
```

**Error Response (401):**
```json
{
  "message": "Invalid email or password"
}
```

---

### 3. Get User Profile
**Endpoint:** `GET /auth/profile`
**Auth Required:** Yes
**Description:** Retrieve current user's profile

**Response (200):**
```json
{
  "message": "Success",
  "user": {
    "user_id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "address": "123 Main Street, City",
    "role": "user"
  }
}
```

---

### 4. Update User Profile
**Endpoint:** `PUT /auth/profile`
**Auth Required:** Yes
**Description:** Update user profile information

**Request Body:**
```json
{
  "name": "Jane Doe",
  "phone": "9876543210",
  "address": "456 Oak Avenue, City"
}
```

**Response (200):**
```json
{
  "message": "Profile updated successfully",
  "user": {
    "user_id": 1,
    "name": "Jane Doe",
    "email": "john@example.com",
    "phone": "9876543210",
    "address": "456 Oak Avenue, City",
    "role": "user"
  }
}
```

---

## Food Endpoints

### 5. Get All Foods
**Endpoint:** `GET /foods`
**Auth Required:** No
**Description:** Retrieve all available food items

**Query Parameters:**
- `category` (optional): Filter by category
- `search` (optional): Search by name

**Response (200):**
```json
[
  {
    "food_id": 1,
    "name": "Margherita Pizza",
    "category": "Pizza",
    "price": 250.00,
    "description": "Classic pizza with tomato sauce and mozzarella",
    "image_url": "https://example.com/pizza.jpg",
    "is_available": true,
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  },
  {
    "food_id": 2,
    "name": "Chicken Burger",
    "category": "Burgers",
    "price": 150.00,
    "description": "Juicy chicken patty with lettuce and mayo",
    "image_url": "https://example.com/burger.jpg",
    "is_available": true,
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  }
]
```

---

### 6. Get Specific Food
**Endpoint:** `GET /foods/<food_id>`
**Auth Required:** No
**Description:** Retrieve details of a specific food item

**Response (200):**
```json
{
  "food_id": 1,
  "name": "Margherita Pizza",
  "category": "Pizza",
  "price": 250.00,
  "description": "Classic pizza with tomato sauce and mozzarella",
  "image_url": "https://example.com/pizza.jpg",
  "is_available": true,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

**Error Response (404):**
```json
{
  "message": "Food not found"
}
```

---

### 7. Get Foods by Category
**Endpoint:** `GET /foods/category/<category>`
**Auth Required:** No
**Description:** Retrieve foods of a specific category

**Response (200):**
```json
[
  {
    "food_id": 1,
    "name": "Margherita Pizza",
    "category": "Pizza",
    "price": 250.00,
    "description": "Classic pizza with tomato sauce and mozzarella",
    "image_url": "https://example.com/pizza.jpg",
    "is_available": true
  }
]
```

---

### 8. Create Food Item
**Endpoint:** `POST /foods`
**Auth Required:** Yes (Admin only)
**Description:** Add a new food item to the menu

**Request Body:**
```json
{
  "name": "Tikka Masala",
  "category": "Indian",
  "price": 220.00,
  "description": "Tender chicken in creamy tomato-based sauce",
  "image_url": "https://example.com/tikka.jpg"
}
```

**Response (201):**
```json
{
  "message": "Food item created successfully",
  "food_id": 15,
  "name": "Tikka Masala",
  "category": "Indian",
  "price": 220.00,
  "description": "Tender chicken in creamy tomato-based sauce",
  "image_url": "https://example.com/tikka.jpg",
  "is_available": true,
  "created_at": "2024-01-16T14:20:00"
}
```

---

### 9. Update Food Item
**Endpoint:** `PUT /foods/<food_id>`
**Auth Required:** Yes (Admin only)
**Description:** Update an existing food item

**Request Body:**
```json
{
  "name": "Butter Chicken",
  "price": 240.00,
  "description": "Updated description"
}
```

**Response (200):**
```json
{
  "message": "Food item updated successfully",
  "food_id": 15,
  "name": "Butter Chicken",
  "category": "Indian",
  "price": 240.00,
  "description": "Updated description",
  "is_available": true
}
```

---

### 10. Delete Food Item
**Endpoint:** `DELETE /foods/<food_id>`
**Auth Required:** Yes (Admin only)
**Description:** Remove a food item from menu

**Response (200):**
```json
{
  "message": "Food item deleted successfully"
}
```

---

## Order Endpoints

### 11. Create Order
**Endpoint:** `POST /orders`
**Auth Required:** Yes
**Description:** Place a new order

**Request Body:**
```json
{
  "items": [
    {
      "food_id": 1,
      "quantity": 2,
      "price": 250.00
    },
    {
      "food_id": 2,
      "quantity": 1,
      "price": 150.00
    }
  ],
  "total_amount": 650.00
}
```

**Response (201):**
```json
{
  "message": "Order created successfully",
  "order_id": 123,
  "total_amount": 650.00,
  "status": "Pending"
}
```

---

### 12. Get User Orders
**Endpoint:** `GET /orders`
**Auth Required:** Yes
**Description:** Retrieve all orders of the current user

**Response (200):**
```json
[
  {
    "order_id": 123,
    "user_id": 1,
    "total_amount": 650.00,
    "status": "Pending",
    "order_date": "2024-01-16T15:30:00",
    "delivery_date": null,
    "items": [
      {
        "item_id": 1,
        "order_id": 123,
        "food_id": 1,
        "name": "Margherita Pizza",
        "quantity": 2,
        "price": 250.00
      }
    ]
  }
]
```

---

### 13. Get Specific Order
**Endpoint:** `GET /orders/<order_id>`
**Auth Required:** Yes
**Description:** Retrieve details of a specific order

**Response (200):**
```json
{
  "order_id": 123,
  "user_id": 1,
  "total_amount": 650.00,
  "status": "Confirmed",
  "order_date": "2024-01-16T15:30:00",
  "delivery_date": null,
  "items": [
    {
      "item_id": 1,
      "order_id": 123,
      "food_id": 1,
      "name": "Margherita Pizza",
      "quantity": 2,
      "price": 250.00
    }
  ]
}
```

---

### 14. Cancel Order
**Endpoint:** `PUT /orders/<order_id>/cancel`
**Auth Required:** Yes
**Description:** Cancel a pending order

**Response (200):**
```json
{
  "message": "Order cancelled successfully"
}
```

**Error Response (400):**
```json
{
  "message": "Cannot cancel order with status: Delivered"
}
```

---

## Admin Endpoints

### 15. Get All Orders
**Endpoint:** `GET /admin/orders`
**Auth Required:** Yes (Admin only)
**Description:** Retrieve all orders in the system

**Response (200):**
```json
[
  {
    "order_id": 123,
    "user_id": 1,
    "customer_name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "total_amount": 650.00,
    "status": "Pending",
    "order_date": "2024-01-16T15:30:00",
    "items": [...]
  }
]
```

---

### 16. Update Order Status
**Endpoint:** `PUT /admin/orders/<order_id>`
**Auth Required:** Yes (Admin only)
**Description:** Update the status of an order

**Request Body:**
```json
{
  "status": "Confirmed"
}
```

**Valid Statuses:**
- Pending
- Confirmed
- Preparing
- Ready
- Delivered
- Cancelled

**Response (200):**
```json
{
  "message": "Order status updated successfully"
}
```

---

### 17. Get All Users
**Endpoint:** `GET /admin/users`
**Auth Required:** Yes (Admin only)
**Description:** Retrieve all registered users

**Response (200):**
```json
[
  {
    "user_id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "address": "123 Main Street",
    "role": "user",
    "created_at": "2024-01-15T10:30:00"
  },
  {
    "user_id": 2,
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "9876543210",
    "address": "456 Oak Avenue",
    "role": "user",
    "created_at": "2024-01-16T12:00:00"
  }
]
```

---

### 18. Get Dashboard Statistics
**Endpoint:** `GET /admin/dashboard/stats`
**Auth Required:** Yes (Admin only)
**Description:** Get overall statistics for the dashboard

**Response (200):**
```json
{
  "message": "Success",
  "total_users": 42,
  "total_orders": 156,
  "total_revenue": 45230.50,
  "total_foods": 28
}
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden (insufficient permissions) |
| 404 | Not Found |
| 500 | Internal Server Error |

---

## Error Response Format

All error responses follow this format:

```json
{
  "message": "Error description"
}
```

---

## Rate Limiting

Currently not implemented. Should be added for production use.

---

## CORS

Cross-Origin Resource Sharing is enabled for:
- Origin: `http://localhost:3000`
- Methods: GET, POST, PUT, DELETE, OPTIONS
- Headers: Content-Type, Authorization

---

## Example cURL Requests

### Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "phone": "1234567890",
    "address": "Test Address",
    "password": "password123"
  }'
```

### Get Foods
```bash
curl http://localhost:5000/api/foods
```

### Create Order (with token)
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{
    "items": [{"food_id": 1, "quantity": 2, "price": 250}],
    "total_amount": 500
  }'
```
