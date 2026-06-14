from database import mood_collection

def upsert_mood(date, mood):
    """Insert or update a mood entry for the given date."""
    mood_collection.update_one(
        {"date": date},
        {"$set": {"mood": mood}},
        upsert=True
    )

def get_mood_by_date(date):
    """Retrieve mood for a specific date (returns None if not found)."""
    doc = mood_collection.find_one({"date": date}, {"_id": 0, "mood": 1})
    return doc["mood"] if doc else None