from flask import Blueprint, request, jsonify
from config.database import execute_query, execute_single_query
from middleware.auth import admin_required
from utils.validators import handle_error, handle_success

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@admin_bp.route('/orders', methods=['GET'])
@admin_required
def get_all_orders(user_id):
    """Get all orders (Admin only)"""
    try:
        orders = execute_query(
            """SELECT o.*, u.name as customer_name, u.email, u.phone 
               FROM orders o 
               JOIN users u ON o.user_id = u.user_id 
               ORDER BY o.order_date DESC""",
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

@admin_bp.route('/orders/<int:order_id>', methods=['PUT'])
@admin_required
def update_order_status(user_id, order_id):
    """Update order status (Admin only)"""
    try:
        data = request.get_json()
        
        if 'status' not in data:
            return handle_error("Missing required field: status")
        
        status = data['status']
        allowed_statuses = ['Pending', 'Confirmed', 'Preparing', 'Ready', 'Delivered', 'Cancelled']
        
        if status not in allowed_statuses:
            return handle_error(f"Invalid status. Allowed values: {', '.join(allowed_statuses)}")
        
        # Check if order exists
        order = execute_single_query(
            "SELECT * FROM orders WHERE order_id = %s",
            (order_id,)
        )
        
        if not order:
            return handle_error("Order not found", 404)
        
        # Update order status
        execute_query(
            "UPDATE orders SET status = %s WHERE order_id = %s",
            (status, order_id)
        )
        
        return handle_success(message="Order status updated successfully")
    
    except Exception as e:
        return handle_error(f"Error updating order: {str(e)}", 500)

@admin_bp.route('/users', methods=['GET'])
@admin_required
def get_all_users(user_id):
    """Get all registered users (Admin only)"""
    try:
        users = execute_query(
            """SELECT user_id, name, email, phone, address, role, created_at 
               FROM users ORDER BY created_at DESC""",
            fetch=True
        )
        
        if users is None:
            return handle_error("Failed to fetch users", 500)
        
        return jsonify(users)
    
    except Exception as e:
        return handle_error(f"Error fetching users: {str(e)}", 500)

@admin_bp.route('/dashboard/stats', methods=['GET'])
@admin_required
def get_dashboard_stats(user_id):
    """Get dashboard statistics (Admin only)"""
    try:
        # Total users
        users_result = execute_single_query("SELECT COUNT(*) as count FROM users")
        total_users = users_result['count'] if users_result else 0
        
        # Total orders
        orders_result = execute_single_query("SELECT COUNT(*) as count FROM orders")
        total_orders = orders_result['count'] if orders_result else 0
        
        # Total revenue
        revenue_result = execute_single_query(
            "SELECT SUM(total_amount) as total FROM orders WHERE status = 'Delivered'"
        )
        total_revenue = revenue_result['total'] if revenue_result and revenue_result['total'] else 0
        
        # Total food items
        foods_result = execute_single_query("SELECT COUNT(*) as count FROM foods WHERE is_available = TRUE")
        total_foods = foods_result['count'] if foods_result else 0
        
        return handle_success({
            'total_users': total_users,
            'total_orders': total_orders,
            'total_revenue': float(total_revenue) if total_revenue else 0,
            'total_foods': total_foods
        })
    
    except Exception as e:
        return handle_error(f"Error fetching statistics: {str(e)}", 500)
