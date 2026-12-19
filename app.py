import os
import re

from flask import Flask, abort, jsonify, render_template, request, send_from_directory

import data
from config import Config
from db import init_db, save_message

app = Flask(__name__)
app.config.from_object(Config)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=data.PROFILE,
        typed=data.TYPED_ROLES,
        skills=data.SKILLS,
        projects=data.PROJECTS,
        filters=data.FILTERS,
        certificates=data.CERTIFICATES,
    )


@app.route("/download-resume")
def download_resume():
    folder = os.path.join(app.root_path, "static", "files")
    if not os.path.exists(os.path.join(folder, "resume.pdf")):
        abort(404, "Resume not uploaded yet. Put resume.pdf in static/files/.")
    return send_from_directory(folder, "resume.pdf", as_attachment=True, download_name="Prasanna_P_Resume.pdf")


@app.route("/api/contact", methods=["POST"])
def contact():
    payload = request.get_json(silent=True) or {}
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    subject = (payload.get("subject") or "").strip()
    message = (payload.get("message") or "").strip()

    if payload.get("website"):  # hidden honeypot field: bots fill it
        return jsonify(ok=True, message="Thanks! Your message was sent.")

    errors = {}
    if len(name) < 2 or len(name) > 100:
        errors["name"] = "Enter your name (2-100 characters)."
    if not EMAIL_RE.match(email) or len(email) > 150:
        errors["email"] = "Enter a valid email address."
    if len(subject) < 3 or len(subject) > 150:
        errors["subject"] = "Enter a subject (3-150 characters)."
    if len(message) < 10 or len(message) > 3000:
        errors["message"] = "Message must be 10-3000 characters."
    if errors:
        return jsonify(ok=False, errors=errors, message="Please fix the highlighted fields."), 400

    try:
        save_message(name, email, subject, message)
    except Exception as exc:  # database down, wrong password, etc.
        app.logger.error("Database error: %s", exc)
        return jsonify(ok=False, message="Could not save your message right now. Please email me directly."), 500

    return jsonify(ok=True, message="Thanks! Your message was sent. I'll reply soon.")


try:
    init_db()
except Exception as exc:
    print("WARNING: could not initialise MySQL:", exc)

if __name__ == "__main__":
    app.run(debug=True)
