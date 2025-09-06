# backend/routes/user_routes.py
from flask import Blueprint, jsonify,request
from extensions import db
from models.users_model import User
from models.report_model import Report   

user_bp = Blueprint("user", __name__)
# @user_bp.route("/mock", methods=["POST"])
# def create_mock_user():
#     data = request.get_json()

#     new_user = User(
#         name=data.get("name"),
#         phone=data.get("phone")
#     )

#     db.session.add(new_user)
#     db.session.commit()

#     return jsonify({"message": "User created successfully", "user": new_user.to_dict()}), 201

@user_bp.route("/<int:user_id>/my", methods=["GET"])
def get_user_with_reports(user_id):
    # Fetch user
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    # Fetch reports by this user
    reports = Report.query.filter_by(user_id=user_id).all()

    return jsonify({
        "user": user.to_dict(),
        "reports": [report.to_dict() for report in reports]
    }), 200
