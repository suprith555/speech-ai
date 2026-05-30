from flask import Flask, request, jsonify
from flask_cors import CORS
import whisper
import os
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

model = whisper.load_model("base")
HISTORY_FILE = "history.json"

def save_history(text, filename):
    history = []

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            history = json.load(f)

    history.insert(0, {
        "text": text,
        "filename": filename,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4)

@app.route("/")
def home():
    return "Flask Backend Running"

@app.route("/transcribe", methods=["POST"])
def transcribe():
    try:
        file = request.files["file"]
        filename = file.filename
        audio_path = filename

        file.save(audio_path)

        result = model.transcribe(audio_path)
        transcript = result["text"]

        save_history(transcript, filename)

        if os.path.exists(audio_path):
            os.remove(audio_path)

        return jsonify({"transcript": transcript})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/history", methods=["GET"])
def get_history():
    if not os.path.exists(HISTORY_FILE):
        return jsonify([])

    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        history = json.load(f)

    return jsonify(history)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)