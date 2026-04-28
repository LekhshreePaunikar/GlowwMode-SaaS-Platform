from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db
from models.user import User
from models.user_profile import UserProfile
from models.workout import Workout
from models.nutrition_plan import NutritionPlan
from models.message import Message

user_bp = Blueprint("user", __name__)

# -----------------------------------------------------------------------------
# Dashbaord
@user_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.is_admin:
        return redirect(url_for("admin.dashboard"))

    workouts = Workout.query.filter_by(is_archived=False).order_by(Workout.created_at.desc()).all()
    nutrition_plans = NutritionPlan.query.filter_by(is_archived=False).order_by(NutritionPlan.created_at.desc()).all()
    messages = Message.query.filter_by(is_archived=False).order_by(Message.created_at.desc()).all()

    feed = []
    for w in workouts:
        feed.append({"type": "workout", "item": w, "created_at": w.created_at})
    for n in nutrition_plans:
        feed.append({"type": "nutrition", "item": n, "created_at": n.created_at})
    feed.sort(key=lambda x: x["created_at"], reverse=True)

    return render_template(
        "user/dashboard.html",
        feed=feed,
        messages=messages,
        active_tab="dashboard",
    )


@user_bp.route("/workouts")
@login_required
def workouts():
    if current_user.is_admin:
        return redirect(url_for("admin.dashboard"))
    items = Workout.query.filter_by(is_archived=False).order_by(Workout.created_at.desc()).all()
    return render_template("user/workouts.html", workouts=items, active_tab="workouts")


@user_bp.route("/nutrition-plans")
@login_required
def nutrition_plans():
    if current_user.is_admin:
        return redirect(url_for("admin.dashboard"))
    items = NutritionPlan.query.filter_by(is_archived=False).order_by(NutritionPlan.created_at.desc()).all()
    return render_template("user/nutrition_plans.html", nutrition_plans=items, active_tab="nutrition")


@user_bp.route("/messages")
@login_required
def messages():
    if current_user.is_admin:
        return redirect(url_for("admin.dashboard"))
    items = Message.query.filter_by(is_archived=False).order_by(Message.created_at.desc()).all()
    return render_template("user/messages.html", messages=items, active_tab="messages")


# -----------------------------------------------------------------------------
# Profile
@user_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if current_user.is_admin:
        return redirect(url_for("admin.dashboard"))

    profile = current_user.profile
    if not profile:
        profile = UserProfile(user_id=current_user.id)
        db.session.add(profile)
        db.session.commit()

    if request.method == "POST":
        action = request.form.get("action")

        if action == "update_account":
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip().lower()

            if not username or not email:
                flash("Username and email are required.", "danger")
                return redirect(url_for("user.profile"))

            existing_user = User.query.filter(User.username == username, User.id != current_user.id).first()
            if existing_user:
                flash("Username is already taken.", "danger")
                return redirect(url_for("user.profile"))

            existing_email = User.query.filter(User.email == email, User.id != current_user.id).first()
            if existing_email:
                flash("Email is already in use.", "danger")
                return redirect(url_for("user.profile"))

            current_user.username = username
            current_user.email = email
            db.session.commit()
            flash("Account details updated.", "success")

        elif action == "change_password":
            current_password = request.form.get("current_password", "")
            new_password = request.form.get("new_password", "")
            confirm_new = request.form.get("confirm_new_password", "")

            if not current_user.check_password(current_password):
                flash("Current password is incorrect.", "danger")
                return redirect(url_for("user.profile"))

            if new_password != confirm_new:
                flash("New passwords do not match.", "danger")
                return redirect(url_for("user.profile"))

            if len(new_password) < 6:
                flash("New password must be at least 6 characters.", "danger")
                return redirect(url_for("user.profile"))

            current_user.set_password(new_password)
            db.session.commit()
            flash("Password updated successfully.", "success")

        elif action == "update_profile":
            profile.full_name = request.form.get("full_name", "").strip() or None
            profile.phone_number = request.form.get("phone_number", "").strip() or None
            profile.gender = request.form.get("gender") or None
            profile.age = _parse_int(request.form.get("age"))
            profile.date_of_birth = _parse_date(request.form.get("date_of_birth"))

            profile.height_cm = _parse_float(request.form.get("height_cm"))
            profile.weight_kg = _parse_float(request.form.get("weight_kg"))
            profile.waist_cm = _parse_float(request.form.get("waist_cm"))
            profile.hip_cm = _parse_float(request.form.get("hip_cm"))
            profile.chest_cm = _parse_float(request.form.get("chest_cm"))
            profile.body_fat_percentage = _parse_float(request.form.get("body_fat_percentage"))
            profile.muscle_mass_percentage = _parse_float(request.form.get("muscle_mass_percentage"))
            profile.update_bmi()

            profile.fitness_goal = request.form.get("fitness_goal") or None
            profile.activity_level = request.form.get("activity_level") or None
            profile.preferred_workout_type = request.form.get("preferred_workout_type") or None

            profile.dietary_preference = request.form.get("dietary_preference") or None
            profile.allergies = request.form.get("allergies", "").strip() or None
            profile.medical_conditions = request.form.get("medical_conditions", "").strip() or None
            profile.current_medications = request.form.get("current_medications", "").strip() or None
            profile.sleep_hours_per_day = _parse_float(request.form.get("sleep_hours_per_day"))
            profile.water_intake_litres_per_day = _parse_float(request.form.get("water_intake_litres_per_day"))
            profile.stress_level = request.form.get("stress_level") or None

            db.session.commit()
            flash("Profile updated successfully.", "success")

        return redirect(url_for("user.profile"))

    return render_template("user/profile.html", profile=profile, active_tab="profile")


def _parse_int(value):
    try:
        return int(value) if value and value.strip() else None
    except (ValueError, TypeError):
        return None


def _parse_float(value):
    try:
        return float(value) if value and value.strip() else None
    except (ValueError, TypeError):
        return None


def _parse_date(value):
    from datetime import date
    try:
        if value and value.strip():
            return date.fromisoformat(value.strip())
        return None
    except (ValueError, TypeError):
        return None
