
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "resume-maker-secret")
app.config["MAX_CONTENT_LENGTH"] = 3 * 1024 * 1024

UPLOAD_FOLDER = os.path.join("static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create")
def create_resume():
    return render_template("form.html")


@app.route("/generate", methods=["POST"])
def generate():

    selected_template = request.form.get("template", "classic")

    if selected_template != "classic":
        return render_template(
            "form.html",
            error="Premium aur Pro templates jald hi available honge."
        ), 403

    data = {
        "name": request.form.get("name", "").strip(),
        "father_name": request.form.get("father_name", "").strip(),
        "dob": request.form.get("dob", "").strip(),
        "email": request.form.get("email", "").strip(),
        "mobile": request.form.get("mobile", "").strip(),
        "about": request.form.get("about", "").strip(),
        "objective": request.form.get("objective", "").strip(),
        "education": request.form.get("education", "").strip(),
        "skills": request.form.get("skills", "").strip(),
        "experience": request.form.get("experience", "").strip(),
        "projects": request.form.get("projects", "").strip(),
        "certifications": request.form.get("certifications", "").strip(),
        "achievements": request.form.get("achievements", "").strip(),
        "hobbies": request.form.get("hobbies", "").strip(),
        "local_address": request.form.get("local_address", "").strip(),
        "permanent_address": request.form.get("permanent_address", "").strip()
    }

    if not data["name"]:
        return render_template(
            "form.html",
            error="Please enter your full name."
        ), 400

    photo = request.files.get("photo")
    photo_url = None

    if photo and photo.filename:
        if not allowed_file(photo.filename):
            return render_template(
                "form.html",
                error="Only PNG, JPG, JPEG and WEBP photos are allowed."
            ), 400

        original_name = secure_filename(photo.filename)
        extension = original_name.rsplit(".", 1)[1].lower()
        filename = f"{uuid.uuid4().hex}.{extension}"

        photo.save(os.path.join(UPLOAD_FOLDER, filename))
        photo_url = f"uploads/{filename}"

    return render_template(
        "resume.html",
        data=data,
        photo_url=photo_url
    )


@app.errorhandler(413)
def file_too_large(error):
    return "Photo size 3 MB se kam honi chahiye. Back jaakar dobara try karein.", 413


if __name__ == "__main__":
    app.run(debug=True)
