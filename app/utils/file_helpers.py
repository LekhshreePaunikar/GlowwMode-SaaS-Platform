import os
import uuid
from werkzeug.utils import secure_filename
from flask import current_app


def allowed_file(filename, allowed_extensions):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions


def save_file(file, subfolder, allowed_extensions):
    """
    Save an uploaded file to the static/uploads/<subfolder> directory.
    Returns the relative path for storing in the database, or None on failure.
    """
    if not file or file.filename == "":
        return None, None

    filename = secure_filename(file.filename)
    ext = filename.rsplit(".", 1)[1].lower() if "." in filename else ""

    if ext not in allowed_extensions:
        return None, None

    unique_name = f"{uuid.uuid4().hex}.{ext}"
    upload_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], subfolder)
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, unique_name)
    file.save(file_path)

    relative_url = f"uploads/{subfolder}/{unique_name}"
    return relative_url, ext


def delete_file(relative_url):
    """Delete a file given its relative URL (e.g. uploads/workouts/abc.mp4)."""
    if not relative_url:
        return
    full_path = os.path.join(current_app.root_path, "static", relative_url)
    if os.path.exists(full_path):
        os.remove(full_path)
