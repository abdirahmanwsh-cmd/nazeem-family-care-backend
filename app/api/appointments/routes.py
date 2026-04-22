from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.appointment import Appointment
from app.models.user import User
from app.api.appointments import appointments_bp


@appointments_bp.post("/")
@jwt_required()
def book_appointment():
    data = request.get_json()
    patient_id = int(get_jwt_identity())

    appointment = Appointment(
        patient_id=patient_id,
        full_name=data["full_name"],
        email=data["email"],
        phone=data["phone"],
        date=data["date"],
        time=data["time"],
        reason=data["reason"],
    )
    db.session.add(appointment)
    db.session.commit()
    return jsonify(appointment.to_dict()), 201


@appointments_bp.get("/my")
@jwt_required()
def get_my_appointments():
    patient_id = int(get_jwt_identity())
    appointments = Appointment.query.filter_by(patient_id=patient_id).order_by(Appointment.created_at.desc()).all()
    return jsonify([a.to_dict() for a in appointments]), 200


@appointments_bp.get("/")
@jwt_required()
def get_all_appointments():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    appointments = Appointment.query.order_by(Appointment.created_at.desc()).all()
    return jsonify([a.to_dict() for a in appointments]), 200


@appointments_bp.patch("/<int:appointment_id>/status")
@jwt_required()
def update_appointment_status(appointment_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    appointment = Appointment.query.get_or_404(appointment_id)
    appointment.status = request.get_json().get("status", appointment.status)
    db.session.commit()
    return jsonify(appointment.to_dict()), 200
