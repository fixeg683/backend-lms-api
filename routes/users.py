from flask import Blueprint, request, jsonify

users = Blueprint("users", __name__)

@users.route("/api/users/register", methods=["POST"])
def register():

    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    # Save user to Supabase here

    return jsonify({"message": "User registered"}), 201
