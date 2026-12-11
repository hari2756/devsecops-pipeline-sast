from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__)

# REMEDIATED: Strong salted PBKDF2/scrypt password hash instead of MD5
STORED_ADMIN_HASH = generate_password_hash("admin")

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username = data.get("username", "")
    password = data.get("password", "")

    if username == "admin" and check_password_hash(STORED_ADMIN_HASH, password):
        return jsonify({"status": "authenticated", "user": username}), 200
    
    return jsonify({"status": "unauthorized"}), 401