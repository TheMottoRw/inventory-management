# models/user.py
from sqlalchemy.engine import default

from database import db

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(255))
    role = db.Column(db.String(20),default="staff")  # admin, manager, staff
