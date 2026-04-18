from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pickle

app = Flask(__name__, static_folder=".")
CORS(app)

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Serve frontend
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(".", path)

# API
@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.json["text"]

    X = vectorizer.transform([text])
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][1]

    keywords = [
        "otp", "click", "urgent", "free", "win",
        "money", "offer", "verify", "bank",
        "account", "login", "password", "link"
    ]

    found = [k for k in keywords if k in text.lower()]

    keyword_score = len(found) * 0.2
    final_score = min(prob + keyword_score, 1.0)

    if pred == 1 or len(found) >= 2:
        verdict = "⚠️ SCAM / PHISHING"
        risk = "HIGH"
    elif len(found) == 1:
        verdict = "⚠️ SUSPICIOUS"
        risk = "MEDIUM"
    else:
        verdict = "✅ SAFE"
        risk = "LOW"

    return jsonify({
        "verdict": verdict,
        "risk": risk,
        "score": round(final_score, 2),
        "keywords": found
    })

if __name__ == "__main__":
    app.run(debug=True)