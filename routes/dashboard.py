from flask import Blueprint, render_template, jsonify
from helpers.auth import role_required
from models.product import Product
from models.transaction import Transaction

dashboard_bp = Blueprint("dashboard_bp", __name__)

@dashboard_bp.route("/")
def home():
    return render_template("login.html")


@dashboard_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@dashboard_bp.route("/api/dashboard/stats")
@role_required(["admin", "manager"])
def stats():

    total_products = Product.query.count()

    low_stock = Product.query.filter(
        Product.quantity <= Product.minimum_stock
    ).count()

    low_stock_list = Product.query.filter(
        Product.quantity <= Product.minimum_stock
    ).limit(5).all()

    transactions = Transaction.query.count()

    return jsonify({
        "total_products": total_products,
        "low_stock": low_stock,
        "transactions": transactions,

        "low_stock_items": [
            {
                "name": p.name,
                "qty": p.quantity,
                "min": p.minimum_stock
            } for p in low_stock_list
        ]
    })

@dashboard_bp.route("/stock")
def stock_page():
    return render_template("stock.html")