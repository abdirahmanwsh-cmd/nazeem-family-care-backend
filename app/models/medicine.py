import os
from flask import has_request_context, request
from app.extensions import db


class Medicine(db.Model):
    __tablename__ = "medicines"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    category = db.Column(db.String(100), nullable=True)
    image_url = db.Column(db.String(300), nullable=True)
    requires_prescription = db.Column(db.Boolean, default=False)

    def to_dict(self):
        image_url = self.image_url
        if image_url:
            if image_url.startswith("/static/") or image_url.startswith("static/"):
                base_url = os.getenv("APP_BASE_URL")
                if not base_url and has_request_context():
                    base_url = request.host_url.rstrip("/")
                if not base_url:
                    base_url = "http://localhost:5000"
                if image_url.startswith("/"):
                    image_url = base_url + image_url
                else:
                    image_url = base_url + "/" + image_url

        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "stock": self.stock,
            "category": self.category,
            "image_url": image_url,
            "requires_prescription": self.requires_prescription,
        }
