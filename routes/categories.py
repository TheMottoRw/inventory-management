from flask import Blueprint, request, jsonify
from models.category import Categories
from database import db
from helpers.auth import role_required

category_bp = Blueprint("category_bp", __name__)

@category_bp.route("/api/categories", methods=["POST"])
@role_required(["admin", "manager"])
def create_category():

    data = request.json

    category = Categories(
        name=data["name"]
    )

    db.session.add(category)
    db.session.commit()

    return jsonify({"message": "Category created"})


@category_bp.route("/api/categories", methods=["GET"])
@role_required(["admin", "manager", "staff"])
def get_categories():

    categories = Categories.query.all()

    return jsonify([
        {
            "id": c.id,
            "name": c.name
        }
        for c in categories
    ])

@category_bp.route("/api/categories/<int:id>", methods=["PUT"])
@role_required(["admin", "manager"])
def update_category(id):

    data = request.json

    category = Categories.query.get_or_404(id)
    category.name = data["name"]

    db.session.commit()

    return jsonify({"message": "Category updated"})

@category_bp.route("/api/categories/<int:id>", methods=["DELETE"])
@role_required(["admin"])
def delete_category(id):

    category = Categories.query.get_or_404(id)

    db.session.delete(category)
    db.session.commit()

    return jsonify({"message": "Category deleted"})


