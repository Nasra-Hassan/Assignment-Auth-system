from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
)
from app.extensions import db
from app.models import User
from app.schemas import RegisterSchema, LoginSchema

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


@auth_bp.post("/register")
def register():
    schema = RegisterSchema()

    try:
        data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify(err.messages), 400

    username = data["username"]
    email = data["email"]
    password = data["password"]

    # Check username
    if User.query.filter_by(username=username).first():
        return jsonify({
            "error": "Username already exists."
        }), 409

    # Check email
    if User.query.filter_by(email=email).first():
        return jsonify({
            "error": "Email already exists."
        }), 409

    user = User(
        username=username,
        email=email
    )

    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully."
    }), 201
    
@auth_bp.post("/login")
def login():
    schema = LoginSchema()

    try:
        data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify(err.messages), 400

    email = data["email"]
    password = data["password"]

    # Find the user by email
    user = User.query.filter_by(email=email).first()

    # Check if user exists and password is correct
    if not user or not user.check_password(password):
        return jsonify({
            "error": "Invalid email or password."
        }), 401

    # Generate JWT
    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful.",
        "access_token": access_token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    }), 200
    
@auth_bp.get("/me")
@jwt_required()
def get_current_user():
    # Get the user ID stored in the JWT
    user_id = get_jwt_identity()

    # Find the user in the database
    user = User.query.get(user_id)

    # Safety check
    if not user:
        return jsonify({
            "error": "User not found."
        }), 404

    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    }), 200    