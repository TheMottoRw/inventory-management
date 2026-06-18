# services/stock_service.py

from models.product import Product
from models.transaction import Transaction
from database import db

def stock_in(product_id, qty, user_id, desc):
    product = Product.query.get(product_id)
    product.quantity += float(qty)

    tx = Transaction(
        product_id=product_id,
        user_id=user_id,
        transaction_type="IN",
        quantity=qty,
        description=desc
    )

    db.session.add(tx)
    db.session.commit()


def stock_out(product_id, qty, user_id, desc):
    product = Product.query.get(product_id)

    if product.quantity < float(qty):
        return "Insufficient stock"

    product.quantity -= float(qty)

    tx = Transaction(
        product_id=product_id,
        user_id=user_id,
        transaction_type="OUT",
        quantity=qty,
        description=desc
    )

    db.session.add(tx)
    db.session.commit()

    return "OK"