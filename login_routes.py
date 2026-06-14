from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from database import db  # import the database object from your database.py

login_routes = Blueprint("login_routes", __name__)

# ----------------------------
# Login route
# ----------------------------
@login_routes.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({"success": False, "message": "Email and password required"}), 400

        # Find user in MongoDB
        user = db.users.find_one({"email": email})
        if not user or not check_password_hash(user["password"], password):
            return jsonify({"success": False, "message": "Invalid credentials"}), 401

        # Return success
        return jsonify({
            "success": True,
            "user": {
                "id": str(user["_id"]),
                "name": user["name"],
                "email": user["email"]
            }
        }), 200

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500


# ----------------------------
# Optional: Register user route
# ----------------------------
@login_routes.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json()
        name = data.get("name")
        email = data.get("email")
        password = data.get("password")

        if not name or not email or not password:
            return jsonify({"success": False, "message": "All fields required"}), 400

        # Check if user already exists
        if db.users.find_one({"email": email}):
            return jsonify({"success": False, "message": "Email already exists"}), 400

        # Hash password
        hashed_pw = generate_password_hash(password)

        # Insert into MongoDB
        user_id = db.users.insert_one({
            "name": name,
            "email": email,
            "password": hashed_pw
        }).inserted_id

        return jsonify({
            "success": True,
            "user": {
                "id": str(user_id),
                "name": name,
                "email": email
            }
        }), 201

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500