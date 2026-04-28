from datetime import datetime
from models import db


class UserProfile(db.Model):
    __tablename__ = "user_profiles"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True)

    # Personal Details
    full_name = db.Column(db.String(150))
    age = db.Column(db.Integer)
    gender = db.Column(db.String(20))
    date_of_birth = db.Column(db.Date)
    phone_number = db.Column(db.String(20))

    # Physical Measurements
    height_cm = db.Column(db.Float)
    weight_kg = db.Column(db.Float)
    body_mass_index = db.Column(db.Float)
    waist_cm = db.Column(db.Float)
    hip_cm = db.Column(db.Float)
    chest_cm = db.Column(db.Float)
    body_fat_percentage = db.Column(db.Float)
    muscle_mass_percentage = db.Column(db.Float)

    # Fitness Goals
    fitness_goal = db.Column(db.String(50), comment="weight_loss, muscle gain, endurance, flexibility, general wellness", )
    activity_level = db.Column(db.String(50), comment="sedentary, lightly active, moderately active, very active", )
    preferred_workout_type = db.Column(db.String(50), comment="cardio, strength training, yoga, pilates, mixed", )

    # Health and Wellness
    dietary_preference = db.Column(db.String(50), comment="vegetarian, non-vegetarian, vegan, keto, balanced", )
    allergies = db.Column(db.Text)
    medical_conditions = db.Column(db.Text)
    current_medications = db.Column(db.Text)
    sleep_hours_per_day = db.Column(db.Float)
    water_intake_litres_per_day = db.Column(db.Float)
    stress_level = db.Column(db.String(20), comment="low, medium, high", )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def calculate_bmi(self):
        if self.height_cm and self.weight_kg and self.height_cm > 0:
            height_m = self.height_cm / 100
            return round(self.weight_kg / (height_m ** 2), 2)
        return None

    def update_bmi(self):
        self.body_mass_index = self.calculate_bmi()

    def __repr__(self):
        return f"<UserProfile user_id={self.user_id}>"
