from flask import Blueprint

appointments_bp = Blueprint("appointments", __name__)

from app.api.appointments import routes  # noqa
