from pymongo import MongoClient
from pymongo.errors import ConfigurationError, ServerSelectionTimeoutError

# -------------------------------
# MongoDB Connection
# -------------------------------
MONGO_URI = "mongodb+srv://vishwutharani53626_db_user:Vish7206@cluster0.zqyadt7.mongodb.net/adaptive_learning_system?retryWrites=true&w=majority"

# Add timeout (prevents hanging)
client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000,
    connectTimeoutMS=10000
)

# -------------------------------
# Database
# -------------------------------
db = client["adaptive_learning_system"]

# -------------------------------
# Collections
# -------------------------------
tasks_collection     = db["tasks"]
mood_collection      = db["moods"]
journal_collection   = db["journal"]
timetable_collection = db["timetable"]
test_collection      = db["tests"]

reminder_collection  = db["reminders"]
quotes_collection    = db["quotes"]
countdown_collection = db["countdown"]
reports_collection   = db["reports"]

# -------------------------------
# Test Connection
# -------------------------------
def check_connection():
    try:
        client.admin.command('ping')
        print("✅ Database Connected Successfully")
    except ConfigurationError as ce:
        print("❌ Configuration Error:", ce)
        print("👉 Possible causes: Wrong URI / missing dnspython")
    except ServerSelectionTimeoutError as se:
        print("❌ Server Timeout:", se)
        print("👉 Possible causes: IP not whitelisted / cluster paused")
    except Exception as e:
        print("❌ Unexpected Error:", e)

# Run test
if __name__ == "__main__":
    check_connection()

# -------------------------------
# Local fallback data
# -------------------------------
tasks_db = [
    {"name": "Task 1", "status": "completed"},
    {"name": "Task 2", "status": "completed"},
    {"name": "Task 3", "status": "pending"},
    {"name": "Task 4", "status": "pending"},
    {"name": "Task 5", "status": "pending"}
]