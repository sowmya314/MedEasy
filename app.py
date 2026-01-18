from flask import Flask
from dotenv import load_dotenv
from pymongo import MongoClient
import os
from db import users
from auth import auth

load_dotenv()

app = Flask(__name__)
app.secret_key = "dev-secret"

app.register_blueprint(auth)

@app.route('/')
def home():
    return "Hello, Flask!"

if __name__ == '__main__':
    app.run(debug=True)

