# models/transaction.py
from database import db
from datetime import datetime

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    product_id = db.Column(db.Integer, db.ForeignKey("products.id"))
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    transaction_type = db.Column(db.String(10))  # IN / OUT / ADJUSTMENT
    quantity = db.Column(db.Float)
    description = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)