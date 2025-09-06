# backend/routes/feedback_routes.py
from flask import Blueprint, request, jsonify

feedback_bp = Blueprint("feedback", __name__)

# simple counter to fake feedback IDs
feedback_counter = 1

@feedback_bp.route("/users/<int:user_id>/feedback", methods=["POST"])
def create_feedback(user_id):
    global feedback_counter
    data = request.get_json()
    text = data.get("feedback_text")

    if not text:
        return jsonify({"error": "Feedback text is required"}), 400

    # Fake ID generator
    feedback_id = feedback_counter
    feedback_counter += 1

    return jsonify({
        "feedback_id": feedback_id,
        "text": text
    }), 201
