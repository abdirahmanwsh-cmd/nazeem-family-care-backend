from flask import Blueprint

pharmacy_bp = Blueprint("pharmacy", __name__)

from app.api.pharmacy import routes  # noqa
