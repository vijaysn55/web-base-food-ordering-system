-- Important SQL Queries for Food Ordering System

-- ==================== USER QUERIES ====================

-- Get user by email
SELECT * FROM users WHERE email = 'user@example.com';

-- Get all users
SELECT user_id, name, email, phone, role, created_at FROM users;

-- Count total users
SELECT COUNT(*) as total_users FROM users;

-- ==================== FOOD QUERIES ====================

-- Get all available foods
SELECT * FROM foods WHERE is_available = TRUE ORDER BY category, name;

-- Get foods by category
SELECT * FROM foods WHERE category = 'Pizza' AND is_available = TRUE;

-- Get food by ID
SELECT * FROM foods WHERE food_id = 1;

-- Count foods by category
SELECT category, COUNT(*) as count FROM foods WHERE is_available = TRUE GROUP BY category;

-- ==================== ORDER QUERIES ====================

-- Get all orders
SELECT o.*, u.name as customer_name, u.email, u.phone 
FROM orders o 
JOIN users u ON o.user_id = u.user_id 
ORDER BY o.order_date DESC;

-- Get user's orders
SELECT * FROM orders WHERE user_id = 2 ORDER BY order_date DESC;

-- Get order details with items
SELECT o.*, 
       GROUP_CONCAT(f.name, ' (Qty: ', oi.quantity, ')' SEPARATOR ', ') as items
FROM orders o
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN foods f ON oi.food_id = f.food_id
WHERE o.order_id = 1
GROUP BY o.order_id;

-- Get orders with their items
SELECT o.order_id, u.name, o.total_amount, o.status, o.order_date,
       oi.food_id, f.name, oi.quantity, oi.price
FROM orders o
JOIN users u ON o.user_id = u.user_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN foods f ON oi.food_id = f.food_id
ORDER BY o.order_date DESC;

-- Count orders by status
SELECT status, COUNT(*) as count FROM orders GROUP BY status;

-- Get total revenue
SELECT SUM(total_amount) as total_revenue FROM orders WHERE status = 'Delivered';

-- Get revenue by date
SELECT DATE(order_date) as date, SUM(total_amount) as daily_revenue 
FROM orders 
WHERE status = 'Delivered'
GROUP BY DATE(order_date)
ORDER BY date DESC;

-- ==================== ADMIN QUERIES ====================

-- Dashboard statistics
SELECT 
    (SELECT COUNT(*) FROM users) as total_users,
    (SELECT COUNT(*) FROM orders) as total_orders,
    (SELECT COUNT(*) FROM foods WHERE is_available = TRUE) as total_foods,
    (SELECT SUM(total_amount) FROM orders WHERE status = 'Delivered') as total_revenue;

-- Get pending orders
SELECT o.*, u.name as customer_name 
FROM orders o 
JOIN users u ON o.user_id = u.user_id 
WHERE o.status = 'Pending'
ORDER BY o.order_date ASC;

-- Get recent orders
SELECT o.*, u.name as customer_name 
FROM orders o 
JOIN users u ON o.user_id = u.user_id 
ORDER BY o.order_date DESC 
LIMIT 10;

-- Top selling foods
SELECT f.name, f.category, SUM(oi.quantity) as total_sold, SUM(oi.quantity * oi.price) as revenue
FROM order_items oi
JOIN foods f ON oi.food_id = f.food_id
GROUP BY oi.food_id
ORDER BY total_sold DESC
LIMIT 10;

-- ==================== UPDATE QUERIES ====================

-- Update order status
UPDATE orders SET status = 'Delivered' WHERE order_id = 1;

-- Update food availability
UPDATE foods SET is_available = FALSE WHERE food_id = 5;

-- Update user profile
UPDATE users SET phone = '1234567890', address = 'New Address' WHERE user_id = 2;

-- ==================== DELETE QUERIES ====================

-- Soft delete food (mark unavailable)
UPDATE foods SET is_available = FALSE WHERE food_id = 5;

-- Delete cart items for a user
DELETE FROM cart_items WHERE user_id = 2;

-- ==================== ANALYTICS QUERIES ====================

-- Customer spending analysis
SELECT u.name, COUNT(o.order_id) as total_orders, SUM(o.total_amount) as total_spent
FROM users u
LEFT JOIN orders o ON u.user_id = o.user_id
GROUP BY u.user_id
ORDER BY total_spent DESC;

-- Most ordered items
SELECT f.name, COUNT(oi.item_id) as times_ordered, SUM(oi.quantity) as total_quantity
FROM order_items oi
JOIN foods f ON oi.food_id = f.food_id
GROUP BY oi.food_id
ORDER BY times_ordered DESC;

-- Average order value
SELECT AVG(total_amount) as average_order_value FROM orders;

-- Order completion rate
SELECT 
    COUNT(CASE WHEN status = 'Delivered' THEN 1 END) as delivered,
    COUNT(CASE WHEN status = 'Cancelled' THEN 1 END) as cancelled,
    COUNT(*) as total,
    ROUND((COUNT(CASE WHEN status = 'Delivered' THEN 1 END) / COUNT(*)) * 100, 2) as completion_rate
FROM orders;
