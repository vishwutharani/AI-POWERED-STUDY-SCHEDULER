from flask import Blueprint, request, jsonify
from bson import ObjectId
from datetime import datetime
from services.ai_engine import calculate_priority
from database import (
    tasks_collection,
    mood_collection,
    journal_collection,
    timetable_collection,
    test_collection
)

scheduler = Blueprint("scheduler", __name__)

# =====================================================
# ---------------- TASK ROUTES ----------------
# =====================================================

# ADD TASK
@scheduler.route("/add-task", methods=["POST"])
def add_task():
    data = request.json
    title = data.get("title")
    date = data.get("date")

    if not title or not date:
        return jsonify({"error": "Title and Date are required"}), 400

    priority = calculate_priority(date)

    task = {
        "title": title,
        "date": date,
        "priority": priority,
        "status": "Pending",
        "created_at": datetime.now()  # track creation time
    }

    result = tasks_collection.insert_one(task)
    task["_id"] = str(result.inserted_id)

    return jsonify({"message": "Task Added Successfully", "task": task})

# GET ALL TASKS
@scheduler.route("/get-tasks", methods=["GET"])
def get_tasks():
    tasks = list(tasks_collection.find())
    for task in tasks:
        task["_id"] = str(task["_id"])
    return jsonify(tasks)

# GET TODAY'S TASKS
@scheduler.route("/tasks-today", methods=["GET"])
def tasks_today():
    today = datetime.now().date()
    tasks = list(tasks_collection.find({
        "created_at": {
            "$gte": datetime.combine(today, datetime.min.time()),
            "$lte": datetime.combine(today, datetime.max.time())
        }
    }))
    for task in tasks:
        task["_id"] = str(task["_id"])
    return jsonify(tasks)

# UPDATE TASK
@scheduler.route("/update-task/<task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.json
    update_data = {}

    if "title" in data:
        update_data["title"] = data["title"]
    if "date" in data:
        update_data["date"] = data["date"]
    if "status" in data:
        update_data["status"] = data["status"]

    tasks_collection.update_one({"_id": ObjectId(task_id)}, {"$set": update_data})
    return jsonify({"message": "Task updated successfully"})

# COMPLETE TASK
@scheduler.route("/complete-task/<task_id>", methods=["PUT"])
def complete_task(task_id):
    tasks_collection.update_one({"_id": ObjectId(task_id)}, {"$set": {"status": "Completed"}})
    return jsonify({"message": "Task marked as completed"})

# DELETE TASK
@scheduler.route("/delete-task/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    tasks_collection.delete_one({"_id": ObjectId(task_id)})
    return jsonify({"message": "Task deleted successfully"})


# =====================================================
# ---------------- MOOD ROUTES ----------------
# =====================================================

@scheduler.route("/add-mood", methods=["POST"])
def add_mood():
    data = request.json
    mood = data.get("mood")

    if not mood:
        return jsonify({"error": "Mood is required"}), 400

    mood_entry = {
        "mood": mood,
        "created_at": datetime.now()
    }

    mood_collection.insert_one(mood_entry)

    # AI Advice
    if mood == "Happy":
        advice = "Great mood! This is the perfect time for focused study."
    elif mood == "Tired":
        advice = "You seem tired. Take a short break and drink water."
    elif mood == "Stressed":
        advice = "You look stressed. Try deep breathing for 5 minutes."
    else:
        advice = "Stay consistent and maintain your schedule."

    return jsonify({"message": "Mood recorded", "advice": advice})

# GET ALL MOODS
@scheduler.route("/get-moods", methods=["GET"])
def get_moods():
    moods = list(mood_collection.find())
    for mood in moods:
        mood["_id"] = str(mood["_id"])
    return jsonify(moods)

# GET TODAY'S MOODS
@scheduler.route("/moods-today", methods=["GET"])
def moods_today():
    today = datetime.now().date()
    moods = list(mood_collection.find({
        "created_at": {
            "$gte": datetime.combine(today, datetime.min.time()),
            "$lte": datetime.combine(today, datetime.max.time())
        }
    }))
    for mood in moods:
        mood["_id"] = str(mood["_id"])
    return jsonify(moods)


# =====================================================
# ---------------- JOURNAL ROUTES ----------------
# =====================================================

@scheduler.route("/add-journal", methods=["POST"])
def add_journal():
    data = request.json
    data["created_at"] = datetime.now()
    journal_collection.insert_one(data)
    return jsonify({"message": "Journal entry added successfully"})

@scheduler.route("/get-journals", methods=["GET"])
def get_journals():
    journals = list(journal_collection.find())
    for journal in journals:
        journal["_id"] = str(journal["_id"])
    return jsonify(journals)

@scheduler.route("/journals-today", methods=["GET"])
def journals_today():
    today = datetime.now().date()
    journals = list(journal_collection.find({
        "created_at": {
            "$gte": datetime.combine(today, datetime.min.time()),
            "$lte": datetime.combine(today, datetime.max.time())
        }
    }))
    for journal in journals:
        journal["_id"] = str(journal["_id"])
    return jsonify(journals)


# =====================================================
# ---------------- TIMETABLE ROUTES ----------------
# =====================================================

@scheduler.route("/add-timetable", methods=["POST"])
def add_timetable():
    data = request.json
    data["created_at"] = datetime.now()
    timetable_collection.insert_one(data)
    return jsonify({"message": "Timetable entry added successfully"})

@scheduler.route("/get-timetable", methods=["GET"])
def get_timetable():
    timetable = list(timetable_collection.find())
    for entry in timetable:
        entry["_id"] = str(entry["_id"])
    return jsonify(timetable)

@scheduler.route("/timetable-today", methods=["GET"])
def timetable_today():
    today = datetime.now().date()
    timetable = list(timetable_collection.find({
        "created_at": {
            "$gte": datetime.combine(today, datetime.min.time()),
            "$lte": datetime.combine(today, datetime.max.time())
        }
    }))
    for entry in timetable:
        entry["_id"] = str(entry["_id"])
    return jsonify(timetable)


# =====================================================
# ---------------- TEST / QUIZ ROUTES ----------------
# =====================================================

@scheduler.route("/add-test", methods=["POST"])
def add_test():
    data = request.json
    data["created_at"] = datetime.now()
    test_collection.insert_one(data)
    return jsonify({"message": "Test question added successfully"})

@scheduler.route("/get-tests", methods=["GET"])
def get_tests():
    tests = list(test_collection.find())
    for test in tests:
        test["_id"] = str(test["_id"])
    return jsonify(tests)

@scheduler.route("/tests-today", methods=["GET"])
def tests_today():
    today = datetime.now().date()
    tests = list(test_collection.find({
        "created_at": {
            "$gte": datetime.combine(today, datetime.min.time()),
            "$lte": datetime.combine(today, datetime.max.time())
        }
    }))
    for test in tests:
        test["_id"] = str(test["_id"])
    return jsonify(tests)