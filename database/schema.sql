-- Food Ordering System Database Schema
-- Create database
CREATE DATABASE IF NOT EXISTS food_ordering_db;
USE food_ordering_db;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address TEXT NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('user', 'admin') DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_role (role)
);

-- Foods table
CREATE TABLE IF NOT EXISTS foods (
    food_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    description TEXT,
    image_url VARCHAR(255),
    is_available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_available (is_available)
);

-- Orders table
CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    status ENUM('Pending', 'Confirmed', 'Preparing', 'Ready', 'Delivered', 'Cancelled') DEFAULT 'Pending',
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    delivery_date TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_status (status),
    INDEX idx_order_date (order_date)
);

-- Order items table
CREATE TABLE IF NOT EXISTS order_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    food_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (food_id) REFERENCES foods(food_id),
    INDEX idx_order_id (order_id),
    INDEX idx_food_id (food_id)
);

-- Cart items table (optional, for persistent cart)
CREATE TABLE IF NOT EXISTS cart_items (
    cart_item_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    food_id INT NOT NULL,
    quantity INT NOT NULL,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (food_id) REFERENCES foods(food_id),
    INDEX idx_user_id (user_id),
    UNIQUE KEY unique_user_food (user_id, food_id)
);

-- Sample data - Users
INSERT INTO users (name, email, phone, address, password_hash, role) VALUES
('Admin User', 'admin@example.com', '1234567890', '123 Admin Street, City', '$2b$12$xPQKvDr6pMJCFgnI1cLPOeT9Lq8gEiGv7K7K5K5K5K5K5K5K5K5K', 'admin'),
('John Doe', 'user@example.com', '9876543210', '456 User Avenue, City', '$2b$12$xPQKvDr6pMJCFgnI1cLPOeT9Lq8gEiGv7K7K5K5K5K5K5K5K5K', 'user'),
('Jane Smith', 'jane@example.com', '5551234567', '789 Jane Street, City', '$2b$12$xPQKvDr6pMJCFgnI1cLPOeT9Lq8gEiGv7K7K5K5K5K5K5K5K5K', 'user');

-- Sample data - Foods
INSERT INTO foods (name, category, price, description, image_url) VALUES
('Margherita Pizza', 'Pizza', 250.00, 'Classic pizza with tomato sauce, mozzarella, and basil', '/images/food/pizza.svg'),
('Pepperoni Pizza', 'Pizza', 280.00, 'Pizza with tomato sauce, mozzarella, and pepperoni', '/images/food/pizza.svg'),
('Chicken Burger', 'Burgers', 150.00, 'Juicy chicken patty with lettuce, tomato, and mayo', '/images/food/burger.svg'),
('Vegetable Burger', 'Burgers', 120.00, 'Healthy vegetable patty with fresh vegetables', '/images/food/burger.svg'),
('Chicken Noodles', 'Noodles', 140.00, 'Stir-fried noodles with tender chicken pieces', '/images/food/noodles.svg'),
('Vegetable Noodles', 'Noodles', 100.00, 'Fresh vegetable stir-fried noodles', '/images/food/noodles.svg'),
('Egg Fried Noodles', 'Noodles', 110.00, 'Crispy noodles with scrambled eggs and vegetables', '/images/food/noodles.svg'),
('Chicken Fried Rice', 'Chinese', 160.00, 'Aromatic rice with chicken and mixed vegetables', '/images/food/chinese.svg'),
('Shrimp Fried Rice', 'Chinese', 190.00, 'Fried rice with succulent shrimp and vegetables', '/images/food/chinese.svg'),
('Vegetable Fried Rice', 'Chinese', 130.00, 'Vegetarian fried rice with assorted vegetables', '/images/food/chinese.svg'),
('Paneer Tikka', 'Indian', 200.00, 'Grilled paneer cubes with yogurt and spices', '/images/food/indian.svg'),
('Chicken Tikka Masala', 'Indian', 220.00, 'Tender chicken in creamy tomato-based sauce', '/images/food/indian.svg'),
('Butter Naan', 'Indian', 50.00, 'Soft and fluffy Indian bread with butter', '/images/food/indian.svg');

-- Sample data - Orders
INSERT INTO orders (user_id, total_amount, status) VALUES
(2, 530.00, 'Delivered'),
(2, 280.00, 'Confirmed'),
(3, 350.00, 'Pending');

-- Sample data - Order items
INSERT INTO order_items (order_id, food_id, quantity, price) VALUES
(1, 1, 2, 250.00),
(1, 5, 1, 140.00),
(2, 2, 1, 280.00),
(3, 3, 2, 150.00),
(3, 7, 1, 110.00);
