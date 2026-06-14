# routes/reports_routes.py
from flask import Blueprint, jsonify
from services.reports_service import generate_report

reports_routes = Blueprint("reports_routes", __name__)

@reports_routes.route("/", methods=["GET"])
def get_reports():
    report = generate_report()
    return jsonify(report)