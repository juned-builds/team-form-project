from fastapi import FastAPI, Form
import json
import os

app = FastAPI()

DB_FILE = "db.json"


def load_data():
    if not os.path.exists(DB_FILE):
        return []

    try:
        with open(DB_FILE, "r") as file:
            data = json.load(file)

        # Make sure data is a list
        if not isinstance(data, list):
            return []

        return data

    except json.JSONDecodeError:
        return []


def save_data(data):
    with open(DB_FILE, "w") as file:
        json.dump(data, file, indent=4)


@app.get("/")
def home():
    return {"message": "FastAPI server is running"}


@app.post("/submit")
def submit_form(
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(""),
    message: str = Form(""),
    gender: str = Form(""),
    country: str = Form(""),
    subscribe: str = Form("")
):
    data = load_data()

    new_data = {
        "id": len(data) + 1,
        "name": name,
        "email": email,
        "phone": phone,
        "message": message,
        "gender": gender,
        "country": country,
        "subscribe": subscribe
    }

    data.append(new_data)

    save_data(data)

    return {
        "message": "Data stored successfully",
        "data": new_data
    }