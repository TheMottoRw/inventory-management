# create_admin.py

from app import create_app
from database import db
from models.user import User
from flask_bcrypt import Bcrypt

app = create_app()
bcrypt = Bcrypt(app)


with app.app_context():

    existing = User.query.filter_by(
        email="damn@yopmail.com"
    ).first()


    if existing:
        print("Admin already exists")

    else:

        admin = User(
            name="Admin",
            email="damn@yopmail.com",
            password=bcrypt.generate_password_hash("12345").decode("utf-8"),
            role="admin"
        )

        db.session.add(admin)
        db.session.commit()

        print("Admin created")