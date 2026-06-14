from flask import Blueprint, request, jsonify
from services.countdown_service import add_event, get_all_events, delete_event
from bson import ObjectId

countdown_routes = Blueprint("countdown_routes", __name__)

@countdown_routes.route("/", methods=["GET"])
def get_events():
    try:
        events = get_all_events()
        return jsonify(events), 200   # always returns a JSON array (empty if none)
    except Exception as e:
        print("Error fetching countdown events:", e)
        return jsonify({"error": "Internal server error"}), 500

@countdown_routes.route("/", methods=["POST"])
def create_event():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON data provided"}), 400

    title = data.get("title")
    target_date = data.get("target_date")
    if not title or not target_date:
        return jsonify({"error": "Title and target date are required"}), 400

    try:
        event_id = add_event(title, target_date)
        return jsonify({"message": "Event created", "id": event_id}), 201
    except Exception as e:
        print("Error creating countdown event:", e)
        return jsonify({"error": "Internal server error"}), 500

@countdown_routes.route("/<event_id>", methods=["DELETE"])
def delete_event_by_id(event_id):
    try:
        obj_id = ObjectId(event_id)
    except:
        return jsonify({"error": "Invalid event ID"}), 400

    success = delete_event(obj_id)
    if success:
        return jsonify({"message": "Event deleted"}), 200
    else:
        return jsonify({"error": "Event not found"}), 404

@countdown_routes.route("/", methods=["OPTIONS"])
def options():
    return "", 200