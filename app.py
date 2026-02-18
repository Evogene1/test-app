import os
from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0-dev")

@app.route('/')
def index():
    return jsonify({
        "status": "online",
        "version": APP_VERSION
    })

@app.route('/_health')
def health():
    
    return jsonify({"status": "OK"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)