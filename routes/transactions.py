from flask import Blueprint, request, jsonify
from models.transaction import Transaction
from models.product import Product
from models.user import User
from helpers.auth import role_required
import pandas as pd
from flask import send_file
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

transactions_bp = Blueprint("transactions_bp", __name__)

def build_query(tx_type=None):
    query = Transaction.query

    if tx_type:
        query = query.filter_by(transaction_type=tx_type)

    return query.order_by(Transaction.created_at.desc())
@transactions_bp.route("/api/transactions", methods=["GET"])
@role_required(["admin", "manager"])
def get_transactions():

    tx_type = request.args.get("type")
    product_id = request.args.get("product_id")

    query = Transaction.query

    if tx_type:
        query = query.filter_by(transaction_type=tx_type)

    if product_id:
        query = query.filter_by(product_id=product_id)

    transactions = query.order_by(Transaction.created_at.desc()).all()

    result = []

    for t in transactions:

        product = Product.query.get(t.product_id)
        user = User.query.get(t.user_id)

        result.append({
            "id": t.id,
            "product": product.name if product else "Unknown",
            "user": user.name if user else "Unknown",
            "type": t.transaction_type,
            "quantity": t.quantity,
            "description": t.description,
            "date": t.created_at.strftime("%Y-%m-%d %H:%M")
        })

    return jsonify(result)

@transactions_bp.route("/api/transactions/export/excel")
# @role_required(["admin", "manager"])
def export_excel():

    tx_type = request.args.get("type")
    transactions = build_query(tx_type).all()

    data = []

    for t in transactions:
        product = Product.query.get(t.product_id)
        user = User.query.get(t.user_id)

        data.append({
            "Date": t.created_at.strftime("%Y-%m-%d %H:%M"),
            "Product": product.name if product else "",
            "User": user.name if user else "",
            "Type": t.transaction_type,
            "Quantity": t.quantity,
            "Description": t.description
        })

    df = pd.DataFrame(data)

    output = BytesIO()
    df.to_excel(output, index=False, engine="openpyxl")
    output.seek(0)

    return send_file(
        output,
        download_name="transactions.xlsx",
        as_attachment=True,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

@transactions_bp.route("/api/transactions/export/pdf")
# @role_required(["admin", "manager"])
def export_pdf():

    tx_type = request.args.get("type")
    transactions = build_query(tx_type).all()

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)

    data = [["Date", "Product", "User", "Type", "Qty", "Description"]]

    for t in transactions:
        product = Product.query.get(t.product_id)
        user = User.query.get(t.user_id)

        data.append([
            t.created_at.strftime("%Y-%m-%d %H:%M"),
            product.name if product else "",
            user.name if user else "",
            t.transaction_type,
            str(t.quantity),
            t.description or ""
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.grey),
        ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
        ("GRID", (0,0), (-1,-1), 0.5, colors.black),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ]))

    doc.build([table])
    buffer.seek(0)

    return send_file(
        buffer,
        download_name="transactions.pdf",
        as_attachment=True,
        mimetype="application/pdf"
    )