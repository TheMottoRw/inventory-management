# routes/auth.py
from flask import Blueprint, request, jsonify
from models.user import User
from database import db
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth_bp", __name__)
bcrypt = Bcrypt()

@auth_bp.route("/api/register", methods=["POST"])
def register():
    data = request.json

    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    user = User(
        name=data["name"],
        email=data["email"],
        password=hashed_password,
        role=data.get("role", "staff")
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created"})

@auth_bp.route("/api/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return jsonify({"message": "User not found"}), 404

    if not bcrypt.check_password_hash(user.password, data["password"]):
        return jsonify({"message": "Invalid credentials"}), 401

    token = create_access_token(identity={
        "id": user.id,
        "role": user.role,
        "name": user.name
    })

    return jsonify({
        "token": token,
        "user": {
            "id": user.id,
            "name": user.name,
            "role": user.role
        }
    })

