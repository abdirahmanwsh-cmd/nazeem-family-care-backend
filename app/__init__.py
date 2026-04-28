from flask import Flask
from config import Config
from app.extensions import db, jwt, migrate, cors


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    from app.api.auth import auth_bp
    from app.api.appointments import appointments_bp
    from app.api.calls import calls_bp
    from app.api.ai import ai_bp
    from app.api.pharmacy import pharmacy_bp
    from app.api.prescriptions import prescriptions_bp
    from app.api.orders import orders_bp
    from app.api.payments import payments_bp
    from app.api.admin import admin_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(appointments_bp, url_prefix="/api/appointments")
    app.register_blueprint(calls_bp, url_prefix="/api/calls")
    app.register_blueprint(ai_bp, url_prefix="/api/ai")
    app.register_blueprint(pharmacy_bp, url_prefix="/api/pharmacy")
    app.register_blueprint(prescriptions_bp, url_prefix="/api/prescriptions")
    app.register_blueprint(orders_bp, url_prefix="/api/orders")
    app.register_blueprint(payments_bp, url_prefix="/api/payments")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")

    return app
