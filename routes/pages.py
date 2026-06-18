from flask import Blueprint, render_template

pages_bp = Blueprint("pages_bp", __name__)

@pages_bp.route("/")
def login():
    return render_template("login.html")

@pages_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@pages_bp.route("/categories")
def categories():
    return render_template("categories.html")
@pages_bp.route("/products")
def products():
    return render_template("products.html")

@pages_bp.route("/stock")
def stock():
    return render_template("stock.html")

@pages_bp.route("/transactions")
def transactions():
    return render_template("transactions.html")