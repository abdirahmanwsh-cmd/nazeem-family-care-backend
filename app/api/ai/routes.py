from flask import request, jsonify
from flask_jwt_extended import jwt_required
from app.api.ai import ai_bp
from app.api.ai.symptom_engine import get_symptom_response


@ai_bp.post("/chat")
@jwt_required()
def chat():
    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is required"}), 400

    response = get_symptom_response(message)
    return jsonify(response), 200
