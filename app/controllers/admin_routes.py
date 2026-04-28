from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from models import db
from models.user import User
from models.user_profile import UserProfile
from models.workout import Workout
from models.nutrition_plan import NutritionPlan
from models.message import Message
from utils.decorators import admin_required
from utils.file_helpers import save_file, delete_file
from flask import current_app

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# -----------------------------------------------------------------------------
# Dashboard
@admin_bp.route("/dashboard")
@admin_required
def dashboard():
    total_users = User.query.filter_by(role="user").count()
    total_workouts = Workout.query.filter_by(is_archived=False).count()
    total_nutrition = NutritionPlan.query.filter_by(is_archived=False).count()
    total_messages = Message.query.filter_by(is_archived=False).count()
    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_workouts=total_workouts,
        total_nutrition=total_nutrition,
        total_messages=total_messages,
    )

# -----------------------------------------------------------------------------
# Users
@admin_bp.route("/users")
@admin_required
def users():
    all_users = (
        User.query.filter_by(role="user")
        .order_by(User.created_at.desc())
        .all()
    )
    return render_template("admin/users.html", users=all_users)


@admin_bp.route("/users/<int:user_id>")
@admin_required
def user_detail(user_id):
    user = User.query.get_or_404(user_id)
    return render_template("admin/user_detail.html", user=user, profile=user.profile)

# -----------------------------------------------------------------------------
# Workouts 
@admin_bp.route("/workouts")
@admin_required
def workouts():
    items = Workout.query.order_by(Workout.created_at.desc()).all()
    return render_template("admin/workouts.html", workouts=items)


@admin_bp.route("/workouts/add", methods=["GET", "POST"])
@admin_required
def workout_add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        caption = request.form.get("caption", "").strip()
        file = request.files.get("file")

        if not title:
            flash("Title is required.", "danger")
            return render_template("admin/workout_form.html", workout=None)

        file_url, file_type = None, None
        if file and file.filename:
            file_url, file_type = save_file(
                file, "workouts", current_app.config["ALLOWED_WORKOUT_EXTENSIONS"]
            )
            if file_url is None:
                flash("Invalid file type. Allowed: mp4, mp3.", "danger")
                return render_template("admin/workout_form.html", workout=None)

        workout = Workout(title=title, caption=caption, file_url=file_url, file_type=file_type)
        db.session.add(workout)
        db.session.commit()
        flash("Workout added successfully.", "success")
        return redirect(url_for("admin.workouts"))

    return render_template("admin/workout_form.html", workout=None)


@admin_bp.route("/workouts/<int:workout_id>/edit", methods=["GET", "POST"])
@admin_required
def workout_edit(workout_id):
    workout = Workout.query.get_or_404(workout_id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        caption = request.form.get("caption", "").strip()
        file = request.files.get("file")

        if not title:
            flash("Title is required.", "danger")
            return render_template("admin/workout_form.html", workout=workout)

        if file and file.filename:
            file_url, file_type = save_file(
                file, "workouts", current_app.config["ALLOWED_WORKOUT_EXTENSIONS"]
            )
            if file_url is None:
                flash("Invalid file type. Allowed: mp4, mp3.", "danger")
                return render_template("admin/workout_form.html", workout=workout)
            delete_file(workout.file_url)
            workout.file_url = file_url
            workout.file_type = file_type

        workout.title = title
        workout.caption = caption
        db.session.commit()
        flash("Workout updated.", "success")
        return redirect(url_for("admin.workouts"))

    return render_template("admin/workout_form.html", workout=workout)


@admin_bp.route("/workouts/<int:workout_id>/archive", methods=["POST"])
@admin_required
def workout_archive(workout_id):
    workout = Workout.query.get_or_404(workout_id)
    workout.is_archived = not workout.is_archived
    db.session.commit()
    status = "archived" if workout.is_archived else "restored"
    flash(f"Workout {status}.", "info")
    return redirect(url_for("admin.workouts"))

# -----------------------------------------------------------------------------
# Nutrition Plans 
@admin_bp.route("/nutrition-plans")
@admin_required
def nutrition_plans():
    items = NutritionPlan.query.order_by(NutritionPlan.created_at.desc()).all()
    return render_template("admin/nutrition_plans.html", nutrition_plans=items)


@admin_bp.route("/nutrition-plans/add", methods=["GET", "POST"])
@admin_required
def nutrition_plan_add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        caption = request.form.get("caption", "").strip()
        file = request.files.get("file")

        if not title:
            flash("Title is required.", "danger")
            return render_template("admin/nutrition_plan_form.html", plan=None)

        file_url, file_type = None, None
        if file and file.filename:
            file_url, file_type = save_file(
                file, "nutrition", current_app.config["ALLOWED_NUTRITION_EXTENSIONS"]
            )
            if file_url is None:
                flash("Invalid file type. Allowed: pdf, png, jpg, jpeg.", "danger")
                return render_template("admin/nutrition_plan_form.html", plan=None)

        plan = NutritionPlan(title=title, caption=caption, file_url=file_url, file_type=file_type)
        db.session.add(plan)
        db.session.commit()
        flash("Nutrition plan added successfully.", "success")
        return redirect(url_for("admin.nutrition_plans"))

    return render_template("admin/nutrition_plan_form.html", plan=None)


@admin_bp.route("/nutrition-plans/<int:plan_id>/edit", methods=["GET", "POST"])
@admin_required
def nutrition_plan_edit(plan_id):
    plan = NutritionPlan.query.get_or_404(plan_id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        caption = request.form.get("caption", "").strip()
        file = request.files.get("file")

        if not title:
            flash("Title is required.", "danger")
            return render_template("admin/nutrition_plan_form.html", plan=plan)

        if file and file.filename:
            file_url, file_type = save_file(
                file, "nutrition", current_app.config["ALLOWED_NUTRITION_EXTENSIONS"]
            )
            if file_url is None:
                flash("Invalid file type. Allowed: pdf, png, jpg, jpeg.", "danger")
                return render_template("admin/nutrition_plan_form.html", plan=plan)
            delete_file(plan.file_url)
            plan.file_url = file_url
            plan.file_type = file_type

        plan.title = title
        plan.caption = caption
        db.session.commit()
        flash("Nutrition plan updated.", "success")
        return redirect(url_for("admin.nutrition_plans"))

    return render_template("admin/nutrition_plan_form.html", plan=plan)


@admin_bp.route("/nutrition-plans/<int:plan_id>/archive", methods=["POST"])
@admin_required
def nutrition_plan_archive(plan_id):
    plan = NutritionPlan.query.get_or_404(plan_id)
    plan.is_archived = not plan.is_archived
    db.session.commit()
    status = "archived" if plan.is_archived else "restored"
    flash(f"Nutrition plan {status}.", "info")
    return redirect(url_for("admin.nutrition_plans"))

# -----------------------------------------------------------------------------
# Messages 
@admin_bp.route("/messages")
@admin_required
def messages():
    items = Message.query.order_by(Message.created_at.desc()).all()
    return render_template("admin/messages.html", messages=items)


@admin_bp.route("/messages/add", methods=["GET", "POST"])
@admin_required
def message_add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        file = request.files.get("image")

        if not title or not content:
            flash("Title and content are required.", "danger")
            return render_template("admin/message_form.html", message=None)

        image_url = None
        if file and file.filename:
            image_url, _ = save_file(
                file, "messages", current_app.config["ALLOWED_MESSAGE_IMAGE_EXTENSIONS"]
            )
            if image_url is None:
                flash("Invalid image type. Allowed: png, jpg, jpeg, gif.", "danger")
                return render_template("admin/message_form.html", message=None)

        msg = Message(title=title, content=content, image_url=image_url)
        db.session.add(msg)
        db.session.commit()
        flash("Message posted successfully.", "success")
        return redirect(url_for("admin.messages"))

    return render_template("admin/message_form.html", message=None)


@admin_bp.route("/messages/<int:message_id>/edit", methods=["GET", "POST"])
@admin_required
def message_edit(message_id):
    msg = Message.query.get_or_404(message_id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        file = request.files.get("image")

        if not title or not content:
            flash("Title and content are required.", "danger")
            return render_template("admin/message_form.html", message=msg)

        if file and file.filename:
            image_url, _ = save_file(
                file, "messages", current_app.config["ALLOWED_MESSAGE_IMAGE_EXTENSIONS"]
            )
            if image_url is None:
                flash("Invalid image type. Allowed: png, jpg, jpeg, gif.", "danger")
                return render_template("admin/message_form.html", message=msg)
            delete_file(msg.image_url)
            msg.image_url = image_url

        msg.title = title
        msg.content = content
        db.session.commit()
        flash("Message updated.", "success")
        return redirect(url_for("admin.messages"))

    return render_template("admin/message_form.html", message=msg)


@admin_bp.route("/messages/<int:message_id>/archive", methods=["POST"])
@admin_required
def message_archive(message_id):
    msg = Message.query.get_or_404(message_id)
    msg.is_archived = not msg.is_archived
    db.session.commit()
    status = "archived" if msg.is_archived else "restored"
    flash(f"Message {status}.", "info")
    return redirect(url_for("admin.messages"))
