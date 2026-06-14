from flask import Blueprint, request, jsonify
from bson.objectid import ObjectId
from database import timetable_collection

timetable_routes = Blueprint("timetable_routes", __name__)

# -------------------------------
# GET all timetable slots
# -------------------------------
@timetable_routes.route("/", methods=["GET"])
def get_slots():
    slots = list(timetable_collection.find({}))
    # Convert ObjectId to string for frontend
    for slot in slots:
        slot["_id"] = str(slot["_id"])
    return jsonify(slots)

# -------------------------------
# POST add a new slot
# -------------------------------
@timetable_routes.route("/", methods=["POST"])
def add_slot():
    data = request.json
    required_fields = ["subject", "date", "time", "mode", "day"]
    if not all(field in data for field in required_fields):
        return jsonify({"error":"Missing required fields"}), 400

    timetable_collection.insert_one(data)
    return jsonify({"message":"Slot added"}), 201

# -------------------------------
# PUT update a slot by _id
# -------------------------------
@timetable_routes.route("/", methods=["PUT"])
def update_slot():
    data = request.json
    if "_id" not in data:
        return jsonify({"error":"Missing _id"}), 400

    slot_id = data["_id"]
    update_data = {
        "day": data.get("day"),
        "subject": data.get("subject"),
        "date": data.get("date"),
        "time": data.get("time"),
        "breaks": data.get("breaks",""),
        "mode": data.get("mode","normal")
    }

    timetable_collection.update_one({"_id": ObjectId(slot_id)}, {"$set": update_data})
    return jsonify({"message":"Slot updated"})

# -------------------------------
# DELETE a slot by _id
# -------------------------------
@timetable_routes.route("/", methods=["DELETE"])
def delete_slot():
    data = request.json
    if "_id" not in data:
        return jsonify({"error":"Missing _id"}), 400

    timetable_collection.delete_one({"_id": ObjectId(data["_id"])})
    return jsonify({"message":"Slot deleted"})