from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.medicine import Medicine
from app.models.user import User
from app.api.pharmacy import pharmacy_bp


@pharmacy_bp.get("/")
def get_medicines():
    medicines = Medicine.query.all()
    return jsonify([m.to_dict() for m in medicines]), 200


@pharmacy_bp.get("/categories")
def get_categories():
    results = db.session.query(Medicine.category).distinct().order_by(Medicine.category).all()
    categories = [r[0] for r in results if r[0]]
    return jsonify(categories), 200


@pharmacy_bp.get("/search")
def search_medicines():
    q = request.args.get("q", "").lower()
    category = request.args.get("category", "")

    query = Medicine.query
    if q:
        query = query.filter(
            db.or_(
                Medicine.name.ilike(f"%{q}%"),
                Medicine.category.ilike(f"%{q}%"),
            )
        )
    if category:
        query = query.filter(Medicine.category == category)

    return jsonify([m.to_dict() for m in query.all()]), 200


@pharmacy_bp.post("/")
@jwt_required()
def add_medicine():
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()
    medicine = Medicine(
        name=data["name"],
        description=data.get("description"),
        price=data["price"],
        stock=data.get("stock", 0),
        category=data.get("category"),
        image_url=data.get("image_url"),
        requires_prescription=data.get("requires_prescription", False),
    )
    db.session.add(medicine)
    db.session.commit()
    return jsonify(medicine.to_dict()), 201


@pharmacy_bp.put("/<int:medicine_id>")
@jwt_required()
def update_medicine(medicine_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    medicine = Medicine.query.get_or_404(medicine_id)
    data = request.get_json()

    for field in ["name", "description", "price", "stock", "category", "image_url", "requires_prescription"]:
        if field in data:
            setattr(medicine, field, data[field])

    db.session.commit()
    return jsonify(medicine.to_dict()), 200


@pharmacy_bp.delete("/<int:medicine_id>")
@jwt_required()
def delete_medicine(medicine_id):
    user = User.query.get(int(get_jwt_identity()))
    if user.role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    medicine = Medicine.query.get_or_404(medicine_id)
    db.session.delete(medicine)
    db.session.commit()
    return jsonify({"message": "Medicine deleted"}), 200
