from flask import Blueprint

calls_bp = Blueprint("calls", __name__)

from app.api.calls import routes  # noqa
