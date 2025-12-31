from tinydb import TinyDB, Query

db = TinyDB("memory.json")
User = Query()

def save_name(name):
    db.upsert({"name": name}, User.name.exists())

def get_name():
    data = db.search(User.name.exists())
    return data[0]["name"] if data else None
