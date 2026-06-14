import json
import os
import models

DATA_FILE = os.path.join(os.path.dirname(__file__), "../data/storage.json")

def load_data() -> dict:
    if not os.path.exists(DATA_FILE):
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)
        return {}
    
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_data(data: dict):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_users() -> dict:
    data = load_data()
    return {username: models.User(**user_data) for username, user_data in data.items()}

def save_users(users: dict):
    data = {username: user.to_dict() for username, user in users.items()}
    save_data(data)