from flask import Blueprint

prescriptions_bp = Blueprint("prescriptions", __name__)

from app.api.prescriptions import routes  # noqa
