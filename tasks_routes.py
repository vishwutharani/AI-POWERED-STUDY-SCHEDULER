from flask import Blueprint, request, jsonify
from services.tasks_service import get_tasks, add_task, update_task_status, update_task_subject
from bson import ObjectId
import json

tasks_routes = Blueprint("tasks_routes", __name__)

# Helper to convert ObjectId to string for JSON
def parse_json(data):
    return json.loads(json.dumps(data, default=str))

# ----------------------------
# GET tasks for dashboard
# ----------------------------
@tasks_routes.route("/", methods=["GET"])
def fetch_tasks():
    tasks_data = get_tasks()
    # Convert _id to string
    tasks_data["completed_tasks"] = parse_json(tasks_data["completed_tasks"])
    tasks_data["pending_tasks"] = parse_json(tasks_data["pending_tasks"])
    return jsonify(tasks_data)

# ----------------------------
# Add new task
# ----------------------------
@tasks_routes.route("/", methods=["POST"])
def create_task():
    data = request.json
    subject = data.get("subject")
    if not subject:
        return jsonify({"error": "Task subject is required"}), 400
    add_task(subject)
    return jsonify({"message": "Task added successfully"})

# ----------------------------
# Update task status (Pending <-> Completed) using subject
# ----------------------------
@tasks_routes.route("/", methods=["PATCH"])
def patch_task():
    data = request.json
    subject = data.get("subject")
    status = data.get("status")
    if not subject or not status:
        return jsonify({"error": "Subject and status are required"}), 400
    update_task_status(subject, status)
    return jsonify({"message": "Task status updated"})

# ----------------------------
# Edit task subject by ID (PUT)
# ----------------------------
@tasks_routes.route("/<task_id>", methods=["PUT"])
def edit_task(task_id):
    data = request.json
    new_subject = data.get("subject")
    if not new_subject:
        return jsonify({"error": "New subject is required"}), 400
    try:
        obj_id = ObjectId(task_id)
    except:
        return jsonify({"error": "Invalid task ID"}), 400

    success = update_task_subject(obj_id, new_subject)
    if success:
        return jsonify({"message": "Task updated"})
    else:
        return jsonify({"error": "Task not found"}), 404