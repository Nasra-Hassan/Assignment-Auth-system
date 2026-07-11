from flask import Flask, jsonify
from marshmallow import ValidationError

from app.config import Config
from app.extensions import (
    bcrypt,
    cors,
    db,
    jwt,
    ma,
    migrate,
)
from app.models import User, Task
from app.routes import auth_bp, task_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    ma.init_app(app)
    cors.init_app(app)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)

    # Home route
    @app.route("/")
    def home():
        return {"message": "Authentication API is running"}

    # Global Error Handlers

    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        return jsonify({
            "message": "Validation failed",
            "errors": error.messages
        }), 400

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "message": "Resource not found"
        }), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({
            "message": "Method not allowed"
        }), 405

    @app.errorhandler(500)
    def internal_server_error(error):
        db.session.rollback()
        return jsonify({
            "message": "Internal server error"
        }), 500

    # JWT Error Handlers

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({
            "message": "Token has expired. Please log in again."
        }), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({
            "message": "Invalid token."
        }), 422

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({
            "message": "Authorization token is required."
        }), 401

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return jsonify({
            "message": "Token has been revoked."
        }), 401

    @jwt.needs_fresh_token_loader
    def fresh_token_callback(jwt_header, jwt_payload):
        return jsonify({
            "message": "A fresh token is required."
        }), 401

    return app