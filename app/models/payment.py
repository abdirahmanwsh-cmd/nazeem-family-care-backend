from app.extensions import db
from datetime import datetime


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("orders.id"), nullable=True)
    patient_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    phone_number = db.Column(db.String(20), nullable=False)
    mpesa_receipt = db.Column(db.String(100), nullable=True)
    checkout_request_id = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(20), nullable=False, default="pending")  # pending | completed | failed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "order_id": self.order_id,
            "patient_id": self.patient_id,
            "amount": self.amount,
            "phone_number": self.phone_number,
            "mpesa_receipt": self.mpesa_receipt,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
        }
