from flask import Blueprint, request, jsonify

scheduler_routes = Blueprint("scheduler_routes", __name__)

tasks = []

@scheduler_routes.route("/", methods=["GET", "POST"])
def scheduler():
    if request.method == "POST":
        data = request.json
        tasks.append(data)
        return jsonify(data)
    return jsonify(tasks)