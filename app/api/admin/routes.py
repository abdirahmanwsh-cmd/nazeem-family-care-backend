from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.user import User
from app.models.appointment import Appointment
from app.models.order import Order
from app.models.payment import Payment
from app.models.call_request import CallRequest
from app.models.prescription import Prescription
from app.api.admin import admin_bp


def require_admin():
    user = User.query.get(int(get_jwt_identity()))
    if not user or user.role != "admin":
        return None, (jsonify({"error": "Unauthorized"}), 403)
    return user, None


@admin_bp.get("/stats")
@jwt_required()
def get_stats():
    _, err = require_admin()
    if err:
        return err

    total_revenue = db.session.query(db.func.sum(Payment.amount)).filter_by(status="completed").scalar() or 0

    stats = {
        "users": User.query.filter_by(role="patient").count(),
        "appointments": Appointment.query.count(),
        "appointments_pending": Appointment.query.filter_by(status="pending").count(),
        "orders": Order.query.count(),
        "orders_pending": Order.query.filter_by(status="pending").count(),
        "call_requests": CallRequest.query.count(),
        "call_requests_pending": CallRequest.query.filter_by(status="pending").count(),
        "prescriptions_pending": Prescription.query.filter_by(status="pending").count(),
        "total_revenue": total_revenue,
    }
    return jsonify(stats), 200


@admin_bp.get("/users")
@jwt_required()
def get_users():
    _, err = require_admin()
    if err:
        return err

    users = User.query.order_by(User.id.desc()).all()
    return jsonify([u.to_dict() for u in users]), 200


@admin_bp.delete("/users/<int:user_id>")
@jwt_required()
def delete_user(user_id):
    _, err = require_admin()
    if err:
        return err

    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted"}), 200


@admin_bp.patch("/users/<int:user_id>/role")
@jwt_required()
def update_user_role(user_id):
    _, err = require_admin()
    if err:
        return err

    user = User.query.get_or_404(user_id)
    user.role = request.get_json().get("role", user.role)
    db.session.commit()
    return jsonify(user.to_dict()), 200
