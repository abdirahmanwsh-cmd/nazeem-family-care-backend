from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.order import Order, OrderItem
from app.models.medicine import Medicine
from app.models.user import User
from app.api.orders import orders_bp


@orders_bp.post("/")
@jwt_required()
def place_order():
    patient_id = int(get_jwt_identity())
    data = request.get_json()
    items = data.get("items", [])  # [{ medicine_id, quantity }]

    if not items:
        return jsonify({"error": "Order must have at least one item"}), 400

    total = 0
    order_items = []

    for item in items:
        medicine = Medicine.query.get(item["medicine_id"])
        if not medicine:
            return jsonify({"error": f"Medicine {item['medicine_id']} not found"}), 404
        if medicine.stock < item["quantity"]:
            return jsonify({"error": f"Insufficient stock for {medicine.name}"}), 400

        subtotal = medicine.price * item["quantity"]
        total += subtotal
        order_items.append(OrderItem(
            medicine_id=medicine.id,
            quantity=item["quantity"],
            unit_price=medicine.price,
        ))
        medicine.stock -= item["quantity"]

    order = Order(patient_id=patient_id, total=total)
    db.session.add(order)
    db.session.flush()  # get order.id before commit

    for oi in order_items:
        oi.order_id = order.id
        db.session.add(oi)

    db.session.commit()
    return jsonify(order.to_dict()), 201


@orders_bp.get("/my")
@jwt_required()
def get_my_orders():
    patient_id = int(get_jwt_identity())
    orders = Order.query.filter_by(patient_id=patient_id).order_by(Order.created_at.desc()).all()
    return jsonify([o.to_dict() for o in orders]), 200


@orders_bp.get("/")
@jwt_required()
def get_all_orders():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    orders = Order.query.order_by(Order.created_at.desc()).all()
    return jsonify([o.to_dict() for o in orders]), 200


@orders_bp.patch("/<int:order_id>/status")
@jwt_required()
def update_order_status(order_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    order = Order.query.get_or_404(order_id)
    order.status = request.get_json().get("status", order.status)
    db.session.commit()
    return jsonify(order.to_dict()), 200
