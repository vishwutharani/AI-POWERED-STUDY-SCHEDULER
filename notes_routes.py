from flask import Blueprint, request, jsonify
from services import notes_service  # adjust import path if needed

notes_routes = Blueprint('notes_routes', __name__)

@notes_routes.route('', methods=['POST'])
def create_note():
    data = request.json
    required = ['userId', 'title', 'content']
    if not all(k in data for k in required):
        return jsonify({"error": "Missing required fields"}), 400

    note_id = notes_service.create_note(
        user_id=data['userId'],
        title=data['title'],
        content=data['content'],
        subject=data.get('subject'),
        tags=data.get('tags'),
        session_id=data.get('sessionId')
    )
    return jsonify({"id": note_id, "message": "Note created"}), 201

@notes_routes.route('/<string:user_id>', methods=['GET'])
def get_notes(user_id):
    subject = request.args.get('subject')
    tag = request.args.get('tag')
    notes = notes_service.get_notes(user_id, subject, tag)
    return jsonify(notes)

@notes_routes.route('/note/<string:note_id>', methods=['GET'])
def get_note(note_id):
    note = notes_service.get_note_by_id(note_id)
    if note is None:
        return jsonify({"error": "Note not found"}), 404
    return jsonify(note)

@notes_routes.route('/<string:note_id>', methods=['PUT'])
def update_note(note_id):
    data = request.json
    success = notes_service.update_note(note_id, data)
    if not success:
        return jsonify({"error": "Note not found or no changes"}), 404
    return jsonify({"message": "Note updated"})

@notes_routes.route('/<string:note_id>', methods=['DELETE'])
def delete_note(note_id):
    success = notes_service.delete_note(note_id)
    if not success:
        return jsonify({"error": "Note not found"}), 404
    return jsonify({"message": "Note deleted"})