from flask import Blueprint, request, jsonify
from config.database import execute_query, execute_single_query
from middleware.auth import token_required
from utils.validators import validate_required_fields, handle_error, handle_success
from utils.helpers import get_current_timestamp

orders_bp = Blueprint('orders', __name__, url_prefix='/api/orders')

@orders_bp.route('', methods=['POST'])
@token_required
def create_order(user_id):
    """
    Create a new order
    Expected JSON: {items: [{food_id, quantity, price}, ...], total_amount}
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if 'items' not in data or 'total_amount' not in data:
            return handle_error("Missing required fields: items, total_amount")
        
        items = data['items']
        total_amount = data['total_amount']
        
        if not items or len(items) == 0:
            return handle_error("Order must contain at least one item")
        
        # Create order
        execute_query(
            """INSERT INTO orders (user_id, total_amount, status, order_date)
               VALUES (%s, %s, %s, NOW())""",
            (user_id, total_amount, 'Pending')
        )
        
        # Get the newly created order
        order = execute_single_query(
            "SELECT * FROM orders WHERE user_id = %s ORDER BY order_id DESC LIMIT 1",
            (user_id,)
        )
        
        # Insert order items
        for item in items:
            execute_query(
                """INSERT INTO order_items (order_id, food_id, quantity, price)
                   VALUES (%s, %s, %s, %s)""",
                (order['order_id'], item['food_id'], item['quantity'], item['price'])
            )
        
        return handle_success({
            'order_id': order['order_id'],
            'total_amount': total_amount,
            'status': order['status']
        }, "Order created successfully", 201)
    
    except Exception as e:
        return handle_error(f"Error creating order: {str(e)}", 500)

@orders_bp.route('', methods=['GET'])
@token_required
def get_user_orders(user_id):
    """Get all orders for the current user"""
    try:
        orders = execute_query(
            """SELECT * FROM orders WHERE user_id = %s ORDER BY order_date DESC""",
            (user_id,),
            fetch=True
        )
        
        if orders is None:
            return handle_error("Failed to fetch orders", 500)
        
        # Get items for each order
        for order in orders:
            items = execute_query(
                """SELECT oi.*, f.name FROM order_items oi 
                   JOIN foods f ON oi.food_id = f.food_id 
                   WHERE oi.order_id = %s""",
                (order['order_id'],),
                fetch=True
            )
            order['items'] = items if items else []
        
        return jsonify(orders)
    
    except Exception as e:
        return handle_error(f"Error fetching orders: {str(e)}", 500)

@orders_bp.route('/<int:order_id>', methods=['GET'])
@token_required
def get_order(user_id, order_id):
    """Get a specific order"""
    try:
        order = execute_single_query(
            "SELECT * FROM orders WHERE order_id = %s AND user_id = %s",
            (order_id, user_id)
        )
        
        if not order:
            return handle_error("Order not found", 404)
        
        # Get order items
        items = execute_query(
            """SELECT oi.*, f.name FROM order_items oi 
               JOIN foods f ON oi.food_id = f.food_id 
               WHERE oi.order_id = %s""",
            (order_id,),
            fetch=True
        )
        order['items'] = items if items else []
        
        return jsonify(order)
    
    except Exception as e:
        return handle_error(f"Error fetching order: {str(e)}", 500)

@orders_bp.route('/<int:order_id>/cancel', methods=['PUT'])
@token_required
def cancel_order(user_id, order_id):
    """Cancel an order"""
    try:
        order = execute_single_query(
            "SELECT * FROM orders WHERE order_id = %s AND user_id = %s",
            (order_id, user_id)
        )
        
        if not order:
            return handle_error("Order not found", 404)
        
        if order['status'] not in ['Pending', 'Confirmed']:
            return handle_error("Cannot cancel order with status: " + order['status'])
        
        # Update order status
        execute_query(
            "UPDATE orders SET status = %s WHERE order_id = %s",
            ('Cancelled', order_id)
        )
        
        return handle_success(message="Order cancelled successfully")
    
    except Exception as e:
        return handle_error(f"Error cancelling order: {str(e)}", 500)
