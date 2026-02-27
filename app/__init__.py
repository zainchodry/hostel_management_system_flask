import os
from flask import Flask, redirect, url_for
from config import Config
from app.extensions import db, migrate, login_manager, mail


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), "templates"),
        static_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), "static"),
    )
    app.config.from_object(config_class)

    # ── Extensions ──────────────────────────────────────────
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    mail.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"

    # ── Blueprints ──────────────────────────────────────────
    from app.routes.auth_routes import auth_bp
    from app.routes.hostel_routes import hostel_bp
    from app.routes.room_routes import room_bp
    from app.routes.booking_routes import booking_web_bp
    from app.routes.payment_routes import payment_web_bp
    from app.routes.dashboard_routes import dashboard_web_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(hostel_bp)
    app.register_blueprint(room_bp)
    app.register_blueprint(booking_web_bp)
    app.register_blueprint(payment_web_bp)
    app.register_blueprint(dashboard_web_bp)

    # ── Root redirect ───────────────────────────────────────
    @app.route("/")
    def index():
        return redirect(url_for("auth.login"))

    # ── Error handlers ──────────────────────────────────────
    @app.errorhandler(403)
    def forbidden(e):
        from flask import render_template
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(e):
        from flask import render_template
        return render_template("errors/404.html"), 404

    # ── Create tables ───────────────────────────────────────
    with app.app_context():
        from app.models import user_model, hostel_model, room_model, booking_model, payment_model  # noqa
        db.create_all()

    return app
