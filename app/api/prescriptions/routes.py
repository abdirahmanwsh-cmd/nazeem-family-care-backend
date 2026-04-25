import os
import cloudinary
import cloudinary.uploader
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.prescription import Prescription
from app.models.user import User
from app.api.prescriptions import prescriptions_bp

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET"),
)


@prescriptions_bp.post("/")
@jwt_required()
def upload_prescription():
    patient_id = int(get_jwt_identity())

    if "image" not in request.files:
        return jsonify({"error": "Image file is required"}), 400

    file = request.files["image"]
    upload_result = cloudinary.uploader.upload(file, folder="prescriptions")

    prescription = Prescription(
        patient_id=patient_id,
        image_url=upload_result["secure_url"],
        notes=request.form.get("notes"),
    )
    db.session.add(prescription)
    db.session.commit()
    return jsonify(prescription.to_dict()), 201


@prescriptions_bp.get("/my")
@jwt_required()
def get_my_prescriptions():
    patient_id = int(get_jwt_identity())
    prescriptions = Prescription.query.filter_by(patient_id=patient_id).order_by(Prescription.created_at.desc()).all()
    return jsonify([p.to_dict() for p in prescriptions]), 200


@prescriptions_bp.get("/")
@jwt_required()
def get_all_prescriptions():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    prescriptions = Prescription.query.order_by(Prescription.created_at.desc()).all()
    return jsonify([p.to_dict() for p in prescriptions]), 200


@prescriptions_bp.patch("/<int:prescription_id>/status")
@jwt_required()
def update_prescription_status(prescription_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    prescription = Prescription.query.get_or_404(prescription_id)
    prescription.status = request.get_json().get("status", prescription.status)
    db.session.commit()
    return jsonify(prescription.to_dict()), 200
