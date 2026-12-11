import sqlite3
from markupsafe import escape
from flask import Blueprint, request, jsonify

users_bp = Blueprint("users", __name__)

def get_db_connection():
    conn = sqlite3.connect("enterprise_users.db")
    conn.row_factory = sqlite3.Row
    return conn

@users_bp.route("/profile", methods=["GET"])
def get_user_profile():
    user_id = request.args.get("id", "")
    conn = get_db_connection()
    cursor = conn.cursor()

    # REMEDIATED: Parameterized SQL query prevents SQL injection
    cursor.execute("SELECT id, username, email FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify(dict(user)), 200
    return jsonify({"error": "User not found"}), 404

@users_bp.route("/welcome", methods=["GET"])
def welcome_banner():
    name = request.args.get("name", "Guest")
    
    # REMEDIATED: Explicit HTML escaping via markupsafe.escape() prevents XSS
    safe_name = escape(name)
    return f"<h1>Welcome back to the portal, {safe_name}!</h1>", 200