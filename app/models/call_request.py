from app.extensions import db
from datetime import datetime


class CallRequest(db.Model):
    __tablename__ = "call_requests"

    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    reason = db.Column(db.Text, nullable=False)
    preferred_time = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="pending")  # pending | scheduled | completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "patient_id": self.patient_id,
            "full_name": self.full_name,
            "phone": self.phone,
            "reason": self.reason,
            "preferred_time": self.preferred_time,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
        }
