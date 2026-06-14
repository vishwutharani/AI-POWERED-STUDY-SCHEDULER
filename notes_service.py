from flask import current_app
from bson import ObjectId
from datetime import datetime

def note_helper(note) -> dict:
    """Convert MongoDB document to JSON-serializable dict."""
    return {
        "id": str(note["_id"]),
        "userId": note["userId"],
        "title": note["title"],
        "content": note["content"],
        "subject": note.get("subject", ""),
        "tags": note.get("tags", []),
        "sessionId": note.get("sessionId"),
        "createdAt": note["createdAt"].isoformat() if isinstance(note["createdAt"], datetime) else note["createdAt"],
        "updatedAt": note["updatedAt"].isoformat() if isinstance(note["updatedAt"], datetime) else note["updatedAt"],
    }

def create_note(user_id, title, content, subject=None, tags=None, session_id=None):
    """Insert a new note into the database."""
    db = current_app.config['MONGO_DB']
    notes_coll = db['notes']
    
    note = {
        "userId": user_id,
        "title": title,
        "content": content,
        "subject": subject,
        "tags": tags.split(',') if isinstance(tags, str) else (tags or []),
        "sessionId": session_id,
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    result = notes_coll.insert_one(note)
    return str(result.inserted_id)

def get_notes(user_id, subject=None, tag=None):
    """Retrieve all notes for a user, optionally filtered by subject or tag."""
    db = current_app.config['MONGO_DB']
    notes_coll = db['notes']
    
    query = {"userId": user_id}
    if subject:
        query["subject"] = subject
    if tag:
        query["tags"] = tag   # exact match; for partial, use $regex
    notes = notes_coll.find(query).sort("updatedAt", -1)
    return [note_helper(note) for note in notes]

def get_note_by_id(note_id):
    """Fetch a single note by its ID."""
    db = current_app.config['MONGO_DB']
    notes_coll = db['notes']
    try:
        note = notes_coll.find_one({"_id": ObjectId(note_id)})
    except:
        return None
    return note_helper(note) if note else None

def update_note(note_id, data):
    """Update an existing note with provided fields."""
    db = current_app.config['MONGO_DB']
    notes_coll = db['notes']
    
    update_fields = {}
    if 'title' in data:
        update_fields['title'] = data['title']
    if 'content' in data:
        update_fields['content'] = data['content']
    if 'subject' in data:
        update_fields['subject'] = data['subject']
    if 'tags' in data:
        update_fields['tags'] = data['tags'].split(',') if isinstance(data['tags'], str) else data['tags']
    if 'sessionId' in data:
        update_fields['sessionId'] = data['sessionId']
    update_fields['updatedAt'] = datetime.utcnow()
    
    if not update_fields:
        return False  # nothing to update
    
    result = notes_coll.update_one(
        {"_id": ObjectId(note_id)},
        {"$set": update_fields}
    )
    return result.matched_count > 0

def delete_note(note_id):
    """Delete a note by its ID."""
    db = current_app.config['MONGO_DB']
    notes_coll = db['notes']
    result = notes_coll.delete_one({"_id": ObjectId(note_id)})
    return result.deleted_count > 0