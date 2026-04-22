from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.call_request import CallRequest
from app.models.user import User
from app.api.calls import calls_bp


@calls_bp.post("/")
@jwt_required()
def create_call_request():
    data = request.get_json()
    patient_id = int(get_jwt_identity())

    call = CallRequest(
        patient_id=patient_id,
        full_name=data["full_name"],
        phone=data["phone"],
        reason=data["reason"],
        preferred_time=data["preferred_time"],
    )
    db.session.add(call)
    db.session.commit()
    return jsonify(call.to_dict()), 201


@calls_bp.get("/my")
@jwt_required()
def get_my_calls():
    patient_id = int(get_jwt_identity())
    calls = CallRequest.query.filter_by(patient_id=patient_id).order_by(CallRequest.created_at.desc()).all()
    return jsonify([c.to_dict() for c in calls]), 200


@calls_bp.get("/")
@jwt_required()
def get_all_calls():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    calls = CallRequest.query.order_by(CallRequest.created_at.desc()).all()
    return jsonify([c.to_dict() for c in calls]), 200


@calls_bp.patch("/<int:call_id>/status")
@jwt_required()
def update_call_status(call_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    call = CallRequest.query.get_or_404(call_id)
    call.status = request.get_json().get("status", call.status)
    db.session.commit()
    return jsonify(call.to_dict()), 200
