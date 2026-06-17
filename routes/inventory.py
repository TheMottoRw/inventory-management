# routes/inventory.py
from flask import Blueprint, request, jsonify

from helpers.auth import role_required
from services.stock_service import stock_in, stock_out

inventory_bp = Blueprint("inventory_bp", __name__)

@inventory_bp.route("/api/inventory/in", methods=["POST"])
@role_required(["admin", "manager"])
def stock_in_route():
    data = request.json

    stock_in(
        data["product_id"],
        data["quantity"],
        data.get("user_id", 1),
        data.get("description", "")
    )

    return jsonify({"message": "Stock IN successful"})


@inventory_bp.route("/api/inventory/out", methods=["POST"])
@role_required(["admin", "manager"])
def stock_out_route():
    data = request.json

    result = stock_out(
        data["product_id"],
        data["quantity"],
        data.get("user_id", 1),
        data.get("description", "")
    )

    return jsonify({"message": result})