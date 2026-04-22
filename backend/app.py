import os
import sys
import joblib
from flask import Flask, jsonify, request
from flask_cors import CORS

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from utils.url_features import extract_features

app = Flask(__name__)
CORS(app)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "phishing_model.joblib")
model = joblib.load(os.path.abspath(MODEL_PATH))


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json() or {}
    url = data.get("url", "")
    if not url or not isinstance(url, str):
        return jsonify({"error": "A valid URL is required."}), 400

    features = extract_features(url)
    proba = model.predict_proba([features])[0]
    phishing_score = float(proba[1])
    label = "Phishing" if phishing_score >= 0.5 else "Safe"
    confidence = round(max(phishing_score, 1 - phishing_score) * 100, 2)

    return jsonify({
        "url": url,
        "prediction": label,
        "confidence": confidence,
        "scores": {"safe": float(proba[0]), "phishing": phishing_score},
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)
