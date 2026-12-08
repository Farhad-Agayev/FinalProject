import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_users():
    try:
        with open(os.path.join(BASE_DIR, "users.json"), "r") as file:
            return json.load(file)
    except:
        return []


def save_users(users):
    try:
        with open(os.path.join(BASE_DIR, "users.json"), "w") as file:
            json.dump(users, file, indent=4)
    except:
        print("Ошибка сохранения пользователей!")


def load_history():
    try:
        with open(os.path.join(BASE_DIR, "history.json"), "r") as file:
            return json.load(file)
    except:
        return []


def save_history(history):
    try:
        with open(os.path.join(BASE_DIR, "history.json"), "w") as file:
            json.dump(history, file, indent=4)
    except:
        print("Ошибка сохранения истории!")
