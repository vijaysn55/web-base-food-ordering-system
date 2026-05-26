from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config.config import config
import webbrowser


def create_app(config_name='development'):
    """
    Application factory function
    """

    app = Flask(__name__)

    @app.route("/")
    def home():
        return jsonify({
            "message": "Food Ordering Backend Running Successfully!"
        })

    # Load configuration
    app.config.from_object(config[config_name])

    # Initialize extensions
    CORS(app)
    jwt = JWTManager(app)

    # Register blueprints
    from routes.auth import auth_bp
    from routes.foods import foods_bp
    from routes.orders import orders_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(foods_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(admin_bp)

    # Health check route
    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({'status': 'healthy'}), 200

    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'message': 'Route not found'}), 404

    @app.errorhandler(500)
    def server_error(error):
        return jsonify({'message': 'Internal server error'}), 500

    return app


app = create_app('development')

if __name__ == "__main__":
    webbrowser.open("http://localhost:5000")
    app.run(debug=True)