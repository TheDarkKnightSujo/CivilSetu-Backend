from flask import Blueprint, jsonify

user_bp = Blueprint("user", __name__)

@user_bp.route("/<int:user_id>/<string:pincode>/", methods=["GET"])
def get_user_issues(user_id, pincode):
    # Placeholder for now
    return jsonify({
        "user_id": user_id,
        "pincode": pincode,
        "issues": ["Pothole", "Streetlight not working"]
    })