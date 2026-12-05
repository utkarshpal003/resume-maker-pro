
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("form.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = {
        "name": request.form.get("name"),
        "email": request.form.get("email"),
        "mobile": request.form.get("mobile"),
        "about": request.form.get("about"),
        "objective": request.form.get("objective"),
        "education": request.form.get("education"),
        "skills": request.form.get("skills"),
        "experience": request.form.get("experience"),
        "local_address": request.form.get("local_address"),
        "permanent_address": request.form.get("permanent_address")
    }

    photo = request.files.get("photo")
    photo_url = None

    if photo and photo.filename:
        filename = secure_filename(photo.filename)

        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            photo.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
            photo_url = "uploads/" + filename

    return render_template(
    "resume.html",
    data=data,
    photo_url=photo_url
)


if __name__ == "__main__":
    app.run(debug=True)
