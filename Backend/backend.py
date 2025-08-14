from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# File to store user settings
SETTINGS_FILE = "user_settings.json"

@app.route('/save_settings', methods=['POST'])
def save_settings():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data received"}), 400
    
    # Save to file
    with open(SETTINGS_FILE, 'w') as f:
        json.dump(data, f, indent=4)
    
    return jsonify({"status": "success", "message": "Settings saved"})

@app.route('/')
def home():
    return "Backend is running"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
