# routes/products.py
from flask import Blueprint, request, jsonify
from models.product import Product
from database import db

product_bp = Blueprint("product_bp", __name__)

@product_bp.route("/api/products", methods=["GET"])
def get_products():
    products = Product.query.all()

    return jsonify([
        {
            "id": p.id,
            "name": p.name,
            "quantity": p.quantity
        } for p in products
    ])


# routes/products.py
from helpers.auth import role_required

@product_bp.route("/api/products", methods=["POST"])
@role_required(["admin"])
@product_bp.route("/api/products", methods=["POST"])
@role_required(["admin", "manager"])
def create_product():
    data = request.json

    product = Product(
        code=data["code"],
        name=data["name"],
        quantity=data.get("quantity", 0),
        minimum_stock=data.get("minimum_stock", 0),
        unit=data.get("unit", "pcs"),
        location=data.get("location", "")
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"message": "Product created"})

@product_bp.route("/api/products", methods=["GET"])
@role_required(["admin", "manager"])
def get_products():

    products = Product.query.all()

    return jsonify([
        {
            "id": p.id,
            "code": p.code,
            "name": p.name,
            "quantity": p.quantity,
            "minimum_stock": p.minimum_stock,
            "unit": p.unit,
            "location": p.location
        }
        for p in products
    ])


@product_bp.route("/api/products/<int:id>", methods=["PUT"])
@role_required(["admin", "manager"])
def update_product(id):

    product = Product.query.get_or_404(id)
    data = request.json

    product.code = data["code"]
    product.name = data["name"]
    product.quantity = data["quantity"]
    product.minimum_stock = data["minimum_stock"]
    product.unit = data["unit"]
    product.location = data["location"]

    db.session.commit()

    return jsonify({"message": "Product updated"})

@product_bp.route("/api/products/<int:id>", methods=["DELETE"])
@role_required(["admin"])
def delete_product(id):

    product = Product.query.get_or_404(id)

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "Product deleted"})

@product_bp.route("/api/products/low-stock", methods=["GET"])
@role_required(["admin", "manager", "staff"])
def low_stock_products():

    products = Product.query.filter(
        Product.quantity <= Product.minimum_stock
    ).all()

    return jsonify([
        {
            "id": p.id,
            "code": p.code,
            "name": p.name,
            "quantity": p.quantity,
            "minimum_stock": p.minimum_stock,
            "unit": p.unit
        }
        for p in products
    ])