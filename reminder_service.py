from database import db
from bson.objectid import ObjectId

# Add new reminder
def add_reminder(data):
    result = db.reminders.insert_one({
        "title": data["title"],
        "date": data["date"],
        "time": data["time"]
    })
    return {"message": "Reminder created", "_id": str(result.inserted_id)}

# Get all reminders
def get_reminders():
    reminders = list(db.reminders.find())
    for r in reminders:
        r["_id"] = str(r["_id"])
    return reminders

# Update reminder by ID
def update_reminder(reminder_id, data):
    db.reminders.update_one(
        {"_id": ObjectId(reminder_id)},
        {"$set": {"title": data["title"], "date": data["date"], "time": data["time"]}}
    )
    return {"message": "Reminder updated"}

# Delete reminder by ID
def delete_reminder(reminder_id):
    db.reminders.delete_one({"_id": ObjectId(reminder_id)})
    return {"message": "Reminder deleted"}