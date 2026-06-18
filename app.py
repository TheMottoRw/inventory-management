# app.py
from flask import Flask
from config import Config
from database import db
from flask_jwt_extended import JWTManager  # ✅ correct

from routes.auth import auth_bp, bcrypt
from routes.categories import category_bp
from routes.products import product_bp
from routes.inventory import inventory_bp
from routes.dashboard import dashboard_bp
from routes.pages import pages_bp
from routes.transactions import transactions_bp

jwt = JWTManager()

def create_app():
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static"
    )
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)   # ✅ this now works
    bcrypt.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(product_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(pages_bp)
    app.register_blueprint(transactions_bp)
    app.register_blueprint(category_bp)

    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)