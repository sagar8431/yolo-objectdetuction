from flask import Blueprint, render_template, request
import os
from .detector import detect_objects

main = Blueprint('main', __name__)

UPLOAD_FOLDER = "app/static/uploads"

@main.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]

        if file:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            output_path, detected_objects = detect_objects(filepath)

            return render_template("index.html",output_image=output_path,objects=detected_objects)

    return render_template("index.html")