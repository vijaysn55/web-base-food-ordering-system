import re
from flask import jsonify

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number format"""
    return normalize_phone(phone) is not None

def normalize_phone(phone):
    """Normalize common Indian phone formats to 10 digits."""
    digits = re.sub(r'\D', '', str(phone or ''))

    if len(digits) == 11 and digits.startswith('0'):
        digits = digits[1:]

    if len(digits) == 12 and digits.startswith('91'):
        digits = digits[2:]

    if len(digits) == 10:
        return digits

    return None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    return True, ""

def validate_required_fields(data, required_fields):
    """Check if required fields are present"""
    missing_fields = [field for field in required_fields if field not in data or not data.get(field)]
    
    if missing_fields:
        return False, f"Missing required fields: {', '.join(missing_fields)}"
    
    return True, ""

def handle_error(message, status_code=400):
    """Return error response"""
    return jsonify({'message': message}), status_code

def handle_success(data=None, message="Success", status_code=200):
    """Return success response"""
    response = {'message': message}
    if data:
        response.update(data)
    return jsonify(response), status_code
