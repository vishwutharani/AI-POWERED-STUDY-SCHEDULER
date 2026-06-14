from flask import Blueprint, jsonify
import random

quotes_routes = Blueprint("quotes_routes", __name__)

quotes = [
"Small progress is still progress",
"Consistency beats motivation",
"Stay focused and never give up",
"Your future self will thank you"
]

@quotes_routes.route("/quotes", methods=["GET"])
def get_quote():

    return jsonify({"quote": random.choice(quotes)})