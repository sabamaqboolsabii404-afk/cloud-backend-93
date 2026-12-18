from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>Cloud Backend Deployed Successfully</h1>
    <h2>Name: Saba Maqbool</h2>
    <h2>Registration: INFT231101093</h2>
    <p>{os.getenv('APP_MESSAGE', 'Hello from AWS Docker!')}</p>
    """

app.run(host="0.0.0.0", port=5000)
