from database import countdown_collection
from bson import ObjectId
from datetime import datetime

def add_event(title, target_date):
    event = {
        "title": title,
        "target_date": target_date,
        "created_at": datetime.utcnow()
    }
    result = countdown_collection.insert_one(event)
    return str(result.inserted_id)

def get_all_events():
    events = list(countdown_collection.find().sort("target_date", 1))
    for event in events:
        event["_id"] = str(event["_id"])
    return events

def delete_event(event_id):
    result = countdown_collection.delete_one({"_id": ObjectId(event_id)})
    return result.deleted_count > 0