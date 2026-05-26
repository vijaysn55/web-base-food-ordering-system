from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from config.database import execute_query, execute_single_query
from middleware.auth import token_required
from utils.validators import (
    validate_email, normalize_phone, validate_password,
    validate_required_fields, handle_error, handle_success
)
from utils.helpers import hash_password, verify_password

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """
    User Registration
    Expected JSON: {name, email, phone, address, password}
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'phone', 'address', 'password']
        is_valid, message = validate_required_fields(data, required_fields)
        if not is_valid:
            return handle_error(message)
        
        name = data['name'].strip()
        email = data['email'].strip().lower()
        address = data['address'].strip()
        phone = normalize_phone(data['phone'])

        # Validate email
        if not validate_email(email):
            return handle_error("Invalid email format")
        
        # Validate phone
        if not phone:
            return handle_error("Invalid phone number format")
        
        # Validate password
        is_valid, message = validate_password(data['password'])
        if not is_valid:
            return handle_error(message)
        
        # Check if email already exists
        existing_user = execute_single_query(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )
        
        if existing_user:
            return handle_error("Email already registered")
        
        # Hash password
        password_hash = hash_password(data['password'])
        
        # Insert user into database
        execute_query(
            """INSERT INTO users (name, email, phone, address, password_hash, role, created_at)
               VALUES (%s, %s, %s, %s, %s, %s, NOW())""",
            (name, email, phone, address, password_hash, 'user')
        )
        
        # Get the newly created user
        user = execute_single_query(
            "SELECT user_id, name, email, phone, address, role FROM users WHERE email = %s",
            (email,)
        )
        
        # Create JWT token
        access_token = create_access_token(identity=str(user['user_id']))
        
        return handle_success({
            'token': access_token,
            'user': user
        }, "Registration successful", 201)
    
    except Exception as e:
        return handle_error(f"Registration failed: {str(e)}", 500)

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    User Login
    Expected JSON: {email, password}
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['email', 'password']
        is_valid, message = validate_required_fields(data, required_fields)
        if not is_valid:
            return handle_error(message)
        
        # Find user by email
        user = execute_single_query(
            "SELECT user_id, name, email, phone, address, password_hash, role FROM users WHERE email = %s",
            (data['email'],)
        )
        
        if not user:
            return handle_error("Invalid email or password", 401)
        
        # Verify password
        if not verify_password(user['password_hash'], data['password']):
            return handle_error("Invalid email or password", 401)
        
        # Create JWT token
        access_token = create_access_token(identity=str(user['user_id']))
        
        # Remove password hash from response
        del user['password_hash']
        
        return handle_success({
            'token': access_token,
            'user': user
        }, "Login successful")
    
    except Exception as e:
        return handle_error(f"Login failed: {str(e)}", 500)

@auth_bp.route('/profile', methods=['PUT'])
@token_required
def update_profile(user_id):
    """
    Update user profile
    Expected JSON: {name, phone, address}
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'phone', 'address']
        is_valid, message = validate_required_fields(data, required_fields)
        if not is_valid:
            return handle_error(message)
        
        name = data['name'].strip()
        address = data['address'].strip()
        phone = normalize_phone(data['phone'])

        # Validate phone
        if not phone:
            return handle_error("Invalid phone number format")
        
        # Update user
        execute_query(
            "UPDATE users SET name = %s, phone = %s, address = %s WHERE user_id = %s",
            (name, phone, address, user_id)
        )
        
        # Get updated user
        user = execute_single_query(
            "SELECT user_id, name, email, phone, address, role FROM users WHERE user_id = %s",
            (user_id,)
        )
        
        return handle_success({'user': user}, "Profile updated successfully")
    
    except Exception as e:
        return handle_error(f"Profile update failed: {str(e)}", 500)

@auth_bp.route('/profile', methods=['GET'])
@token_required
def get_profile(user_id):
    """Get user profile"""
    try:
        user = execute_single_query(
            "SELECT user_id, name, email, phone, address, role FROM users WHERE user_id = %s",
            (user_id,)
        )
        
        if not user:
            return handle_error("User not found", 404)
        
        return handle_success({'user': user})
    
    except Exception as e:
        return handle_error(f"Failed to fetch profile: {str(e)}", 500)
