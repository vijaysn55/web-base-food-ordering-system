from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import jsonify

def token_required(f):
    """
    Decorator to require JWT token for protected routes
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            user_id = int(get_jwt_identity())
            return f(user_id, *args, **kwargs)
        except Exception as e:
            return jsonify({'message': 'Unauthorized access', 'error': str(e)}), 401
    
    return decorated

def admin_required(f):
    """
    Decorator to require admin role
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            user_id = int(get_jwt_identity())
            
            # Check if user is admin (you'll need to add this to your user table)
            from config.database import execute_single_query
            user = execute_single_query(
                "SELECT role FROM users WHERE user_id = %s",
                (user_id,)
            )
            
            if not user or user.get('role') != 'admin':
                return jsonify({'message': 'Admin access required'}), 403
            
            return f(user_id, *args, **kwargs)
        except Exception as e:
            return jsonify({'message': 'Unauthorized access', 'error': str(e)}), 401
    
    return decorated
