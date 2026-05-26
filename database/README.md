# Database Documentation

## Database Schema

The Food Ordering System uses MySQL with the following tables:

### Users Table
- `user_id` - Primary key (Auto increment)
- `name` - User's full name
- `email` - Email address (Unique)
- `phone` - Phone number
- `address` - Delivery address
- `password_hash` - Hashed password
- `role` - User role (user/admin)
- `created_at` - Account creation timestamp
- `updated_at` - Last update timestamp

### Foods Table
- `food_id` - Primary key (Auto increment)
- `name` - Food name
- `category` - Food category (Pizza, Burgers, Noodles, Chinese, Indian, etc.)
- `price` - Price of the food item
- `description` - Detailed description
- `image_url` - URL to food image
- `is_available` - Availability status
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Orders Table
- `order_id` - Primary key (Auto increment)
- `user_id` - Reference to user (Foreign key)
- `total_amount` - Total order amount
- `status` - Order status (Pending, Confirmed, Preparing, Ready, Delivered, Cancelled)
- `order_date` - When order was placed
- `delivery_date` - Actual delivery date
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Order Items Table
- `item_id` - Primary key (Auto increment)
- `order_id` - Reference to order (Foreign key)
- `food_id` - Reference to food (Foreign key)
- `quantity` - Quantity ordered
- `price` - Price at time of order

### Cart Items Table (Optional)
- `cart_item_id` - Primary key (Auto increment)
- `user_id` - Reference to user (Foreign key)
- `food_id` - Reference to food (Foreign key)
- `quantity` - Quantity in cart
- `added_at` - When added to cart

## Setup Instructions

1. Create the database:
```bash
mysql -u root -p < database/schema.sql
```

2. Access the database:
```bash
mysql -u root -p food_ordering_db
```

3. View tables:
```sql
SHOW TABLES;
```

4. Run useful queries:
See `queries.sql` for common queries used in the application.

## Sample Data

The schema includes sample data for:
- 3 sample users (1 admin, 2 regular users)
- 14 sample food items across different categories
- 3 sample orders

**Demo Login Credentials:**
- Admin: admin@example.com / admin123
- User: user@example.com / password123

## Backup and Restore

### Backup database:
```bash
mysqldump -u root -p food_ordering_db > backup.sql
```

### Restore database:
```bash
mysql -u root -p food_ordering_db < backup.sql
```

## Important Notes

- All timestamps are automatically managed by the database
- Foreign key constraints ensure data integrity
- Passwords are hashed using bcrypt before storage
- Soft delete is used for foods (marked unavailable instead of deleted)
- Indexes are created on frequently queried columns for performance
