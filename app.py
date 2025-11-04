from flask import Flask, request, jsonify
from pymongo import MongoClient
import os
from dotenv import load_dotenv

app = Flask(__name__)

def serialize(doc):
    return {
        "id": str(doc["_id"]),
        "name": doc.get("name", ""),
        "email": doc.get("email", ""),
        "age": doc.get("age", None),
    }

@app.get("/get-users")
def get_users():
    pass

@app.post("/add-user")
def add_user():
    pass

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
