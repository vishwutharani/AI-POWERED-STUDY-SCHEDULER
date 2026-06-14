from flask import Blueprint, request, jsonify
from services.mood_service import upsert_mood, get_mood_by_date

mood_routes = Blueprint("mood_routes", __name__)

@mood_routes.route("/", methods=["PATCH"])
def update_mood():
    """Create or update a mood entry for a specific date."""
    data = request.json
    date = data.get("date")
    mood = data.get("mood")

    if not date or not mood:
        return jsonify({"error": "Date and mood are required"}), 400

    # Validate mood against allowed list
    allowed_moods = ["happy", "sad", "neutral", "excited", "angry"]
    if mood not in allowed_moods:
        return jsonify({"error": f"Mood must be one of {allowed_moods}"}), 400

    upsert_mood(date, mood)
    return jsonify({"message": "Mood updated successfully"}), 200

@mood_routes.route("/", methods=["GET"])
def get_mood():
    """Retrieve mood for a specific date (optional, for debugging)."""
    date = request.args.get("date")
    if not date:
        return jsonify({"error": "Date parameter required"}), 400
    mood = get_mood_by_date(date)
    return jsonify({"date": date, "mood": mood})