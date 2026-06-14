from database import tasks_collection, mood_collection

def generate_report():
    """
    Generate report for dashboard:
      - Completed tasks (including _id)
      - Pending tasks (including _id)
      - Total tasks
      - Mood statistics
      - Mood calendar
    """
    # Tasks – include _id
    completed_tasks = list(tasks_collection.find({"status": "completed"}))
    pending_tasks = list(tasks_collection.find({"status": "pending"}))
    total_tasks = tasks_collection.count_documents({})

    # Moods
    moods = list(mood_collection.find({}, {"_id": 0, "mood": 1, "date": 1}))
    mood_stats = {}
    mood_calendar = []

    for m in moods:
        mood = m.get("mood")
        date = m.get("date", "")
        mood_stats[mood] = mood_stats.get(mood, 0) + 1
        if date:
            mood_calendar.append({"mood": mood, "date": date})

    # Convert ObjectId to string for JSON
    def parse_id(task):
        task["_id"] = str(task["_id"])
        return task

    return {
        "total_tasks": total_tasks,
        "completed_tasks": [parse_id(t) for t in completed_tasks],
        "pending_tasks": [parse_id(t) for t in pending_tasks],
        "mood_stats": mood_stats,
        "mood_calendar": mood_calendar
    }