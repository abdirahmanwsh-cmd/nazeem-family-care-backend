from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.payment import Payment
from app.models.order import Order
from app.api.payments import payments_bp
from app.api.payments.mpesa import stk_push


@payments_bp.post("/stk-push")
@jwt_required()
def initiate_payment():
    patient_id = int(get_jwt_identity())
    data = request.get_json()

    order_id = data.get("order_id")
    phone_number = data.get("phone_number")
    amount = data.get("amount")

    if not all([phone_number, amount]):
        return jsonify({"error": "phone_number and amount are required"}), 400

    # if tied to an order, verify it belongs to the patient
    if order_id:
        order = Order.query.get(order_id)
        if not order or order.patient_id != patient_id:
            return jsonify({"error": "Order not found"}), 404
        amount = order.total

    result = stk_push(phone_number, amount, order_id or "direct")

    if "CheckoutRequestID" not in result:
        return jsonify({"error": "STK push failed", "details": result}), 502

    payment = Payment(
        patient_id=patient_id,
        order_id=order_id,
        amount=amount,
        phone_number=phone_number,
        checkout_request_id=result["CheckoutRequestID"],
    )
    db.session.add(payment)
    db.session.commit()

    return jsonify({
        "message": "STK push sent. Enter your M-Pesa PIN on your phone.",
        "checkout_request_id": result["CheckoutRequestID"],
        "payment_id": payment.id,
    }), 200


@payments_bp.post("/webhook")
def mpesa_webhook():
    data = request.get_json()

    try:
        callback = data["Body"]["stkCallback"]
        checkout_request_id = callback["CheckoutRequestID"]
        result_code = callback["ResultCode"]

        payment = Payment.query.filter_by(checkout_request_id=checkout_request_id).first()
        if not payment:
            return jsonify({"message": "ok"}), 200

        if result_code == 0:
            items = callback["CallbackMetadata"]["Item"]
            receipt = next((i["Value"] for i in items if i["Name"] == "MpesaReceiptNumber"), None)
            payment.status = "completed"
            payment.mpesa_receipt = receipt

            # mark order as confirmed if tied to one
            if payment.order_id:
                order = Order.query.get(payment.order_id)
                if order:
                    order.status = "confirmed"
        else:
            payment.status = "failed"

        db.session.commit()
    except Exception:
        pass  # never return error to Safaricom webhook

    return jsonify({"message": "ok"}), 200


@payments_bp.get("/my")
@jwt_required()
def get_my_payments():
    patient_id = int(get_jwt_identity())
    payments = Payment.query.filter_by(patient_id=patient_id).order_by(Payment.created_at.desc()).all()
    return jsonify([p.to_dict() for p in payments]), 200
