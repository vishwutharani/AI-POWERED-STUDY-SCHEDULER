from flask import Blueprint, request, jsonify
from services.reminder_service import add_reminder, get_reminders, update_reminder, delete_reminder

reminder_routes = Blueprint("reminder_routes", __name__)

@reminder_routes.route("", methods=["GET"])
def get_all():
    return jsonify(get_reminders())

@reminder_routes.route("", methods=["POST"])
def create():
    data = request.json
    return jsonify(add_reminder(data))

@reminder_routes.route("/<reminder_id>", methods=["PUT"])
def update(reminder_id):
    data = request.json
    return jsonify(update_reminder(reminder_id, data))

@reminder_routes.route("/<reminder_id>", methods=["DELETE"])
def delete(reminder_id):
    return jsonify(delete_reminder(reminder_id))