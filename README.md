# Web-Based Online Food Ordering System

A complete full-stack web application for online food ordering built with React JS (Frontend), Python Flask (Backend), and MySQL (Database).

## 🌟 Features

### User Features
- ✅ User Registration and Login with secure authentication
- ✅ User Profile Management and Update
- ✅ Browse food menu with search and filter by category
- ✅ Add items to cart with quantity management
- ✅ Place food orders with order confirmation
- ✅ Track order status
- ✅ View order history
- ✅ Logout functionality

### Admin Features
- ✅ Admin Login and Dashboard
- ✅ Add, Update, and Delete Food Items
- ✅ Manage Customer Orders (update status)
- ✅ View Registered Users
- ✅ Dashboard Statistics

### Technical Features
- ✅ REST API with proper error handling
- ✅ JWT-based authentication
- ✅ Input validation and sanitization
- ✅ Responsive UI design
- ✅ MySQL database with proper schema
- ✅ CORS-enabled backend
- ✅ Clean code with comments

## 📋 Project Structure

```
project/
├── frontend/                 # React JS Frontend
│   ├── public/              # Static files
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   ├── context/         # React Context (Auth, Cart)
│   │   ├── pages/           # Page components
│   │   ├── styles/          # CSS stylesheets
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── README.md
│
├── backend/                  # Python Flask Backend
│   ├── config/              # Configuration files
│   ├── middleware/          # Authentication middleware
│   ├── routes/              # API endpoints
│   ├── utils/               # Utility functions
│   ├── app.py               # Main Flask app
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variables
│   └── README.md
│
└── database/                # MySQL Database
    ├── schema.sql           # Database schema
    ├── queries.sql          # Useful queries
    └── README.md
```

## 🚀 Quick Start

### Prerequisites
- Node.js and npm
- Python 3.8+
- MySQL Server
- Git

### Step 1: Clone and Setup Frontend

```bash
cd frontend
npm install
npm start
```

Frontend will run on `http://localhost:3000`

### Step 2: Setup Backend

```bash
cd backend

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/Scripts/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Start Flask server
python app.py
```

Backend API will run on `http://localhost:5000`

### Step 3: Setup Database

```bash
# Create database and tables
mysql -u root -p < database/schema.sql

# Or run from MySQL prompt
mysql> source /path/to/database/schema.sql
```

## 📱 Demo Credentials

### Admin Account
- Email: `admin@example.com`
- Password: `admin123`

### Regular User Account
- Email: `user@example.com`
- Password: `password123`

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/profile` - Get user profile (Protected)
- `PUT /api/auth/profile` - Update profile (Protected)

### Foods
- `GET /api/foods` - Get all foods
- `GET /api/foods/<id>` - Get specific food
- `GET /api/foods/category/<name>` - Foods by category
- `POST /api/foods` - Add food (Admin only)
- `PUT /api/foods/<id>` - Update food (Admin only)
- `DELETE /api/foods/<id>` - Delete food (Admin only)

### Orders
- `POST /api/orders` - Create order (Protected)
- `GET /api/orders` - Get user orders (Protected)
- `GET /api/orders/<id>` - Get order details (Protected)
- `PUT /api/orders/<id>/cancel` - Cancel order (Protected)

### Admin
- `GET /api/admin/orders` - Get all orders (Admin only)
- `PUT /api/admin/orders/<id>` - Update order status (Admin only)
- `GET /api/admin/users` - Get all users (Admin only)
- `GET /api/admin/dashboard/stats` - Dashboard stats (Admin only)

## 🗄️ Database Schema

### Tables:
1. **users** - User accounts and profiles
2. **foods** - Food menu items
3. **orders** - Customer orders
4. **order_items** - Items in each order
5. **cart_items** - User shopping cart (optional)

See `database/README.md` for detailed schema information.

## 🎨 Frontend Features

### Pages
- **Home** - Landing page with features and categories
- **Menu** - Browse food items with search and filter
- **Cart** - View and manage cart items
- **Login** - User login page
- **Register** - User registration page
- **Orders** - View order history
- **Order Confirmation** - Confirmation after order placement
- **Admin Dashboard** - Admin management panel

### Components
- **Navigation** - Top navigation bar with cart icon
- **FoodCard** - Display individual food items
- **Protected Routes** - Authentication-based routing

## 🔐 Security Features

- JWT-based authentication
- Password hashing with bcrypt
- Input validation on frontend and backend
- CORS protection
- Protected API endpoints
- SQL injection prevention with parameterized queries

## 📦 Technologies Used

### Frontend
- React JS 18
- React Router v6
- Axios for HTTP requests
- CSS3 with responsive design
- Context API for state management

### Backend
- Python Flask
- Flask-CORS
- Flask-JWT-Extended
- MySQL Connector
- Werkzeug for security

### Database
- MySQL 8.0+
- Proper indexing for performance
- Foreign key constraints

## 🧪 Testing

### Frontend Testing
```bash
cd frontend
npm test
```

### Backend Testing
```bash
cd backend
python -m pytest
```

## 📝 Code Quality

- Clean, readable code with comments
- Consistent naming conventions
- Modular architecture
- Proper error handling
- Input validation

## 🚨 Important Notes

1. **Database Setup**: Make sure MySQL is running before starting the backend
2. **Environment Variables**: Configure `.env` file in backend directory
3. **CORS**: Backend has CORS enabled for frontend
4. **JWT Secret**: Change `SECRET_KEY` and `JWT_SECRET_KEY` in production
5. **Passwords**: Demo passwords are for development only

## 🐛 Troubleshooting

### Backend connection errors
- Ensure MySQL is running
- Check database credentials in `.env`
- Verify database is created with schema

### CORS errors
- Backend must run on `http://localhost:5000`
- Frontend must run on `http://localhost:3000`
- Check CORS is enabled in Flask app

### Port already in use
- Frontend: Change port in package.json scripts
- Backend: Change port in app.py or requirements

## 📚 Additional Resources

- [React Documentation](https://react.dev)
- [Flask Documentation](https://flask.palletsprojects.com)
- [MySQL Documentation](https://dev.mysql.com/doc)
- [JWT Guide](https://jwt.io/introduction)

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this project!

## 📞 Support

For questions or issues, refer to the README files in each directory:
- `frontend/README.md`
- `backend/README.md`
- `database/README.md`

---

**Happy Coding! 🎉**
