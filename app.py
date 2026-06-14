from flask import Flask, render_template
from flask_cors import CORS
from pymongo import MongoClient
import os

# -------------------------------
# Import all route blueprints
# -------------------------------
from routes.timetable_routes import timetable_routes
from routes.reminder_routes import reminder_routes
from routes.quotes_routes import quotes_routes
from routes.countdown_routes import countdown_routes
from routes.reports_routes import reports_routes
from routes.scheduler import scheduler_routes
from routes.login_routes import login_routes
from routes.tasks_routes import tasks_routes
from routes.mood_routes import mood_routes
from routes.notes_routes import notes_routes   # <-- NEW

# -------------------------------
# Create Flask App
# -------------------------------
app = Flask(__name__, template_folder="templates")
CORS(app)

# -------------------------------
# MongoDB Connection (global)
# -------------------------------
# Replace with your actual MongoDB Atlas URI or use environment variable
MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://<username>:<password>@cluster.mongodb.net/studyscheduler?retryWrites=true&w=majority")
try:
    mongo_client = MongoClient(MONGO_URI)
    # Test connection
    mongo_client.admin.command('ping')
    print("✅ MongoDB connected successfully")
    # Make the db accessible to blueprints via app.config
    app.config['MONGO_CLIENT'] = mongo_client
    app.config['MONGO_DB'] = mongo_client.get_default_database()  # or specify name
except Exception as e:
    print(f"❌ MongoDB connection failed: {e}")
    mongo_client = None

# -------------------------------
# Register Blueprints
# -------------------------------
app.register_blueprint(login_routes, url_prefix="/api/auth")
app.register_blueprint(mood_routes, url_prefix='/api/mood')
app.register_blueprint(timetable_routes, url_prefix="/api/timetable")
app.register_blueprint(notes_routes, url_prefix="/api/notes")
app.register_blueprint(reminder_routes, url_prefix="/api/reminder")
app.register_blueprint(quotes_routes, url_prefix="/api/quotes")
app.register_blueprint(countdown_routes, url_prefix="/api/countdown")
app.register_blueprint(reports_routes, url_prefix="/api/reports")
app.register_blueprint(scheduler_routes, url_prefix="/api/scheduler")
app.register_blueprint(tasks_routes, url_prefix="/api/tasks")
  # <-- NEW

# -------------------------------
# HTML Page Routes
# -------------------------------
@app.route("/notes")
def journal_page():
    return render_template("notes.html")

@app.route("/countdown")
def countdown_page():
    return render_template("countdown.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/notes")                 # <-- NEW page for notes
def notes_page():
    return render_template("notes.html")

# -------------------------------
# Home Route (API check)
# -------------------------------
@app.route("/")
def home():
    return {"message": "AI Study Scheduler Backend Running 🚀"}

# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    print("\nRegistered Routes:")
    for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
        print(f"{rule.endpoint:30} -> {rule.rule}")
    app.run(host="0.0.0.0", port=5000, debug=True)