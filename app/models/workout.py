from datetime import datetime
from models import db


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    caption = db.Column(db.Text)
    file_url = db.Column(db.String(500))
    file_type = db.Column(db.String(10), comment="mp4, mp3",)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<Workout {self.title}>"
