# models/product.py
from database import db

class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True)
    name = db.Column(db.String(150))
    quantity = db.Column(db.Float, default=0)
    minimum_stock = db.Column(db.Float)
    unit = db.Column(db.String(50))
    location = db.Column(db.String(100))

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id")  # ✅ MUST MATCH EXACT TABLE NAME
    )