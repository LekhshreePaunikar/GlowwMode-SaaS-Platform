"""
Development utility to drop all tables, recreate them, and seed the default admin user.
WARNING: This destroys all data. Never run in production.
"""

from main import create_app
from models import db
from models.user import User
from models.user_profile import UserProfile


def reset():
    app = create_app()
    with app.app_context():
        print("[INFO] Dropping all tables...")
        db.drop_all()
        print("[INFO] Creating all tables...")
        db.create_all()

        # Create default admin
        admin_email = app.config["ADMIN_EMAIL"]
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

        print(f"[INFO] Default admin created: {admin_email} / {app.config['ADMIN_PASSWORD']}")
        print("[INFO] Database reset complete.")


if __name__ == "__main__":
    reset()
