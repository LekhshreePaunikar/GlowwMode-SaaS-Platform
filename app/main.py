import os
from flask import Flask, redirect, url_for
from flask_login import LoginManager

from config import config_map
from models import db
from models.user import User


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "default")

    app = Flask(__name__)
    app.config.from_object(config_map[config_name])

    # Init extensions
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to continue."
    login_manager.login_message_category = "warning"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    from controllers.auth_routes import auth_bp
    from controllers.user_routes import user_bp
    from controllers.admin_routes import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    @app.route("/")
    def index():
        return redirect(url_for("auth.login"))

    # Auto-create default admin on first run
    with app.app_context():
        db.create_all()
        _create_default_admin(app)

    return app


def _create_default_admin(app):
    from models.user_profile import UserProfile

    admin_email = app.config["ADMIN_EMAIL"]
    existing = User.query.filter_by(email=admin_email).first()
    if not existing:
        admin = User(
            username=app.config["ADMIN_USERNAME"],
            email=admin_email,
            role="admin",
        )
        admin.set_password(app.config["ADMIN_PASSWORD"])
        db.session.add(admin)
        db.session.flush()
        profile = UserProfile(user_id=admin.id)
        db.session.add(profile)
        db.session.commit()
        print(f"[INFO] Default admin created: {admin_email}")


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
