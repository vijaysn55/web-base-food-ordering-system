from flask import Blueprint, request, jsonify
from config.database import execute_query, execute_single_query
from middleware.auth import token_required, admin_required
from utils.validators import validate_required_fields, handle_error, handle_success

foods_bp = Blueprint('foods', __name__, url_prefix='/api/foods')

@foods_bp.route('', methods=['GET'])
def get_all_foods():
    """Get all food items"""
    try:
        foods = execute_query(
            "SELECT * FROM foods WHERE is_available = TRUE ORDER BY category, name",
            fetch=True
        )
        
        if foods is None:
            return handle_error("Failed to fetch foods", 500)
        
        return jsonify(foods)
    
    except Exception as e:
        return handle_error(f"Error fetching foods: {str(e)}", 500)

@foods_bp.route('/<int:food_id>', methods=['GET'])
def get_food(food_id):
    """Get a specific food item"""
    try:
        food = execute_single_query(
            "SELECT * FROM foods WHERE food_id = %s AND is_available = TRUE",
            (food_id,)
        )
        
        if not food:
            return handle_error("Food not found", 404)
        
        return jsonify(food)
    
    except Exception as e:
        return handle_error(f"Error fetching food: {str(e)}", 500)

@foods_bp.route('', methods=['POST'])
@admin_required
def create_food(user_id):
    """
    Create a new food item (Admin only)
    Expected JSON: {name, category, price, description, image_url}
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'category', 'price', 'description']
        is_valid, message = validate_required_fields(data, required_fields)
        if not is_valid:
            return handle_error(message)
        
        # Insert food item
        execute_query(
            """INSERT INTO foods (name, category, price, description, image_url, is_available, created_at)
               VALUES (%s, %s, %s, %s, %s, TRUE, NOW())""",
            (data['name'], data['category'], data['price'], data['description'], 
             data.get('image_url', ''))
        )
        
        # Get the newly created food
        food = execute_single_query(
            "SELECT * FROM foods WHERE name = %s AND category = %s ORDER BY food_id DESC LIMIT 1",
            (data['name'], data['category'])
        )
        
        return handle_success(food, "Food item created successfully", 201)
    
    except Exception as e:
        return handle_error(f"Error creating food: {str(e)}", 500)

@foods_bp.route('/<int:food_id>', methods=['PUT'])
@admin_required
def update_food(user_id, food_id):
    """
    Update a food item (Admin only)
    """
    try:
        data = request.get_json()
        
        # Check if food exists
        food = execute_single_query(
            "SELECT * FROM foods WHERE food_id = %s",
            (food_id,)
        )
        
        if not food:
            return handle_error("Food not found", 404)
        
        # Update food item
        execute_query(
            """UPDATE foods SET name = %s, category = %s, price = %s, 
               description = %s, image_url = %s WHERE food_id = %s""",
            (data.get('name', food['name']),
             data.get('category', food['category']),
             data.get('price', food['price']),
             data.get('description', food['description']),
             data.get('image_url', food['image_url']),
             food_id)
        )
        
        # Get updated food
        updated_food = execute_single_query(
            "SELECT * FROM foods WHERE food_id = %s",
            (food_id,)
        )
        
        return handle_success(updated_food, "Food item updated successfully")
    
    except Exception as e:
        return handle_error(f"Error updating food: {str(e)}", 500)

@foods_bp.route('/<int:food_id>', methods=['DELETE'])
@admin_required
def delete_food(user_id, food_id):
    """
    Delete a food item (Admin only)
    """
    try:
        # Check if food exists
        food = execute_single_query(
            "SELECT * FROM foods WHERE food_id = %s",
            (food_id,)
        )
        
        if not food:
            return handle_error("Food not found", 404)
        
        # Soft delete by marking as unavailable
        execute_query(
            "UPDATE foods SET is_available = FALSE WHERE food_id = %s",
            (food_id,)
        )
        
        return handle_success(message="Food item deleted successfully")
    
    except Exception as e:
        return handle_error(f"Error deleting food: {str(e)}", 500)

@foods_bp.route('/category/<category>', methods=['GET'])
def get_foods_by_category(category):
    """Get foods by category"""
    try:
        foods = execute_query(
            "SELECT * FROM foods WHERE category = %s AND is_available = TRUE ORDER BY name",
            (category,),
            fetch=True
        )
        
        if foods is None:
            return handle_error("Failed to fetch foods", 500)
        
        return jsonify(foods)
    
    except Exception as e:
        return handle_error(f"Error fetching foods: {str(e)}", 500)
