from flask import Blueprint, jsonify
from models.report_model import Report
from extensions import db

report_bp = Blueprint("report", __name__)

@report_bp.route("/users/<int:user_id>/<pincode>/", methods=["GET"])
def get_issues(user_id, pincode):
    reports = Report.query.filter_by(user_id=user_id, pincode=pincode).all()

    if not reports:
        return jsonify({
            "message": "No issues found for this user in the given pincode",
            "user_id": user_id,
            "pincode": pincode,
            "issues": []
        }), 404

    return jsonify({
        "user_id": user_id,
        "pincode": pincode,
        "issues": [i.to_dict() for i in reports]
    }), 200
