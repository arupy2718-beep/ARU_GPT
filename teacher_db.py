from tinydb import TinyDB, Query
import datetime

# Initialize database
db = TinyDB("teacher_logs.json")
Logs = Query()

# ---------------- LOG FUNCTION ----------------
def log(name, message):
    """
    Save a message to the teacher database with timestamp and child name
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db.insert({
        "name": name,
        "message": message,
        "timestamp": timestamp
    })

# ---------------- GET ALL LOGS ----------------
def get_all_logs():
    """
    Returns all logged messages
    """
    return db.all()

# ---------------- GET LOGS BY NAME ----------------
def get_logs_by_name(name):
    """
    Returns all messages by a specific child
    """
    return db.search(Logs.name == name)

# ---------------- DELETE LOGS (OPTIONAL) ----------------
def clear_logs():
    """
    Delete all logs (useful for reset)
    """
    db.truncate()
