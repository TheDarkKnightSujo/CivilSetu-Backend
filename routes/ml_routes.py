# backend/routes/ml_routes.py
from flask import Blueprint, request, jsonify
import joblib

ml_bp = Blueprint("ml", __name__)

# Load your trained ML model (saved earlier as a .pkl)
model = joblib.load("ml_models/issue_classifier.pkl")
vectorizer = joblib.load("ml_models/vectorizer.pkl")

@ml_bp.route("/classify", methods=["POST"])
def classify_issue():
    data = request.get_json()
    text = data.get("description", "")

    if not text:
        return jsonify({"error": "No description provided"}), 400

    # Transform and predict
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]

    return jsonify({"issue_type": prediction})
    