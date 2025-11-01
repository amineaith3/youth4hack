# backend/modules/about.py
from flask import Blueprint, render_template
about_bp = Blueprint("about", __name__, template_folder="../templates")

@about_bp.route("/", methods=["GET"])
def page():
    return render_template("about.html")
