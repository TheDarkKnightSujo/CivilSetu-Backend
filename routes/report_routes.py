# backend/routes/report_routes.py
from flask import Blueprint, jsonify
from models.report_model import Report

report_bp = Blueprint("report", __name__)

@report_bp.route("/reports/<pincode>", methods=["GET"])
def get_reports_by_pincode(pincode):
    reports = Report.query.filter_by(pincode=pincode).all()

    if not reports:
        return jsonify({
            "message": "No issues found in the given pincode",
            "pincode": pincode,
            "issues": []
        }), 404

    return jsonify({
        "pincode": pincode,
        "issues": [i.to_dict() for i in reports]
    }), 200
