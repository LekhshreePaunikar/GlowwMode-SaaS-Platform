from datetime import datetime
from models import db


class NutritionPlan(db.Model):
    __tablename__ = "nutrition_plans"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    caption = db.Column(db.Text)
    file_url = db.Column(db.String(500))
    file_type = db.Column(db.String(10), comment="pdf, png, jpg, jpeg",)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<NutritionPlan {self.title}>"
