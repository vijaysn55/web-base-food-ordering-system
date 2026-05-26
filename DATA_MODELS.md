# Data Models Documentation

This file documents the data models/structures used in the application.

## User Model

```python
class User:
    user_id: int                # Primary Key
    name: str                   # Full name (max 100 chars)
    email: str                  # Email address (unique, max 100 chars)
    phone: str                  # Phone number (max 20 chars)
    address: str                # Delivery address
    password_hash: str          # Hashed password
    role: str                   # 'user' or 'admin'
    created_at: datetime        # Account creation timestamp
    updated_at: datetime        # Last update timestamp
```

### Relationships
- One User → Many Orders
- One User → Many Cart Items

### Example Usage
```python
# Register user
user_data = {
    'name': 'John Doe',
    'email': 'john@example.com',
    'phone': '1234567890',
    'address': '123 Main St',
    'password_hash': hash_password('password123'),
    'role': 'user'
}

# Login user
user = execute_single_query(
    "SELECT * FROM users WHERE email = %s",
    (email,)
)
```

---

## Food Model

```python
class Food:
    food_id: int                # Primary Key
    name: str                   # Food name (max 100 chars)
    category: str               # Category (max 50 chars)
    price: Decimal              # Price (2 decimal places)
    description: str            # Detailed description
    image_url: str              # Image URL (max 255 chars)
    is_available: bool          # Availability status
    created_at: datetime        # Creation timestamp
    updated_at: datetime        # Last update timestamp
```

### Relationships
- One Food → Many Order Items
- One Food → Many Cart Items

### Categories
- Pizza
- Burgers
- Noodles
- Chinese
- Indian
- Desserts
- Beverages

### Example Usage
```python
# Add new food
food_data = {
    'name': 'Margherita Pizza',
    'category': 'Pizza',
    'price': 250.00,
    'description': 'Classic pizza with tomato and cheese',
    'image_url': 'https://example.com/pizza.jpg'
}

# Get foods by category
foods = execute_query(
    "SELECT * FROM foods WHERE category = %s AND is_available = TRUE",
    (category,),
    fetch=True
)
```

---

## Order Model

```python
class Order:
    order_id: int               # Primary Key
    user_id: int                # Foreign Key → User
    total_amount: Decimal       # Total order amount
    status: str                 # 'Pending', 'Confirmed', 'Preparing', 'Ready', 'Delivered', 'Cancelled'
    order_date: datetime        # When order was placed
    delivery_date: datetime     # Actual delivery date (nullable)
    created_at: datetime        # Creation timestamp
    updated_at: datetime        # Last update timestamp
```

### Relationships
- One Order → Many Order Items
- Many Orders → One User

### Status Flow
```
Pending → Confirmed → Preparing → Ready → Delivered
   ↓         ↓           ↓         ↓         ↓
   └─────────┴───────────┴─────────┴─────────┴─ Cancelled (anytime)
```

### Example Usage
```python
# Create order
order_data = {
    'user_id': user_id,
    'total_amount': 500.00,
    'status': 'Pending'
}

# Update order status
execute_query(
    "UPDATE orders SET status = %s WHERE order_id = %s",
    ('Delivered', order_id)
)

# Get user orders
orders = execute_query(
    "SELECT * FROM orders WHERE user_id = %s ORDER BY order_date DESC",
    (user_id,),
    fetch=True
)
```

---

## OrderItem Model

```python
class OrderItem:
    item_id: int                # Primary Key
    order_id: int               # Foreign Key → Order
    food_id: int                # Foreign Key → Food
    quantity: int               # Quantity ordered
    price: Decimal              # Price at time of order
    created_at: datetime        # Creation timestamp
```

### Relationships
- Many Order Items → One Order
- Many Order Items → One Food

### Example Usage
```python
# Add items to order
for item in items:
    execute_query(
        """INSERT INTO order_items (order_id, food_id, quantity, price)
           VALUES (%s, %s, %s, %s)""",
        (order_id, item['food_id'], item['quantity'], item['price'])
    )

# Get order items
items = execute_query(
    """SELECT oi.*, f.name FROM order_items oi
       JOIN foods f ON oi.food_id = f.food_id
       WHERE oi.order_id = %s""",
    (order_id,),
    fetch=True
)
```

---

## CartItem Model

```python
class CartItem:
    cart_item_id: int           # Primary Key
    user_id: int                # Foreign Key → User
    food_id: int                # Foreign Key → Food
    quantity: int               # Quantity in cart
    added_at: datetime          # When added to cart
```

### Relationships
- Many Cart Items → One User
- Many Cart Items → One Food

### Note
Cart items are currently managed in React Context (frontend), not in the database. This table can be used in the future for persistent cart functionality.

---

## API Request/Response Models

### User Registration Request
```json
{
  "name": "string",
  "email": "string",
  "phone": "string",
  "address": "string",
  "password": "string"
}
```

### User Login Request
```json
{
  "email": "string",
  "password": "string"
}
```

### User Login Response
```json
{
  "message": "Login successful",
  "token": "jwt_token_string",
  "user": {
    "user_id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "address": "123 Main St",
    "role": "user"
  }
}
```

### Food Response
```json
{
  "food_id": 1,
  "name": "Margherita Pizza",
  "category": "Pizza",
  "price": 250.00,
  "description": "Classic pizza with tomato and cheese",
  "image_url": "https://example.com/pizza.jpg",
  "is_available": true,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

### Order Request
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
      "price": 200.00
    }
  ],
  "total_amount": 700.00
}
```

### Order Response
```json
{
  "message": "Order created successfully",
  "order_id": 123,
  "total_amount": 700.00,
  "status": "Pending"
}
```

---

## State Management Models

### Frontend - Cart Context
```javascript
{
  items: [
    {
      food_id: 1,
      name: "Pizza",
      category: "Pizza",
      price: 250.00,
      quantity: 2,
      image_url: "..."
    }
  ],
  totalPrice: 500.00,
  totalItems: 2
}
```

### Frontend - Auth Context
```javascript
{
  user: {
    user_id: 1,
    name: "John Doe",
    email: "john@example.com",
    phone: "1234567890",
    address: "123 Main St",
    role: "user"
  },
  isAuthenticated: true,
  isAdmin: false,
  loading: false,
  error: null
}
```

---

## Database Constraints

### Primary Keys
- All tables have an `id` or `{table_name}_id` primary key

### Foreign Keys
- `order_items.order_id` → `orders.order_id`
- `order_items.food_id` → `foods.food_id`
- `orders.user_id` → `users.user_id`
- `cart_items.user_id` → `users.user_id`
- `cart_items.food_id` → `foods.food_id`

### Unique Constraints
- `users.email` - Unique email address
- `cart_items (user_id, food_id)` - One entry per user-food combination

### Indexes
- `users.email`
- `foods.category`
- `foods.is_available`
- `orders.user_id`
- `orders.status`
- `orders.order_date`
- `order_items.order_id`
- `order_items.food_id`

---

## Data Validation Rules

### User
- Name: 1-100 characters, required
- Email: Valid email format, required, unique
- Phone: 10 digits, required
- Address: 1-500 characters, required
- Password: Minimum 6 characters, required
- Role: 'user' or 'admin', default 'user'

### Food
- Name: 1-100 characters, required
- Category: Valid category, required
- Price: Decimal (2 places), > 0, required
- Description: 1-1000 characters
- Image URL: Valid URL format, optional
- Is Available: Boolean, default true

### Order
- User ID: Valid user ID, required
- Total Amount: Decimal (2 places), > 0, required
- Status: Valid status enum, default 'Pending'

### Order Item
- Order ID: Valid order ID, required
- Food ID: Valid food ID, required
- Quantity: Integer > 0, required
- Price: Decimal (2 places), > 0, required
