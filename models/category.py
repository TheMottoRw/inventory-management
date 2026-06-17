# models/category.py
from database import db

class Categories(db.Model):
    __tablename__ = "categories"   # ✅ MUST MATCH FK
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))