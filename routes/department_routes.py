# routes/dept_routes.py
"""
Department Routes (dept_routes.py)
----------------------------------

This module defines API endpoints for department-level operations 
in the reporting system. It allows departments to manage reports, 
update their statuses, and assign workers to handle issues. 

Endpoints:
----------

1. GET /dept/<dept_id>/
   - Fetch all reports belonging to a specific department.
   - Returns report details and a count of total reports.

2. PUT /<dept_id>/<report_id>/status
   - Update the status of a specific report within a department.
   - Accepts a status string from the frontend (e.g., "Ongoing", "Resolved"),
     which is mapped internally to numeric codes for database storage.
   - STATUS_MAP provides mapping from frontend-friendly status labels to DB values.

3. POST /dept/<dept_id>/<report_id>/assign
   - Assign a worker to a specific report within a department.
   - The worker is identified using their phone number.
   - Creates a WorkerReportMapping entry linking the worker to the report.
   - Ensures no duplicate assignments are created.

Models Involved:
----------------
- Report                : Stores issue details reported by citizens.
- Worker                : Stores worker information (contact, assigned dept, etc.).
- WorkerReportMapping   : Junction table mapping workers to reports for task tracking.

Database:
---------
- Uses SQLAlchemy ORM via `db` from extensions.
- Commit/rollback ensures safe updates and error handling.

Usage:
------
- Departments (via the admin portal or backend) can query reports, 
  change their status as work progresses, and assign workers dynamically.
"""

from flask import Blueprint, jsonify,request
from models.report_model import Report
from models.worker_model import Worker
from models.worker_report_mapping_model import WorkerReportMapping
from extensions import db
dept_bp = Blueprint("dept_bp", __name__)

@dept_bp.route("/dept/<int:dept_id>/", methods=["GET"])
def get_reports_by_dept(dept_id):
    reports = Report.query.filter_by(department_id=dept_id).all()
    reports_list = [report.to_dict() for report in reports]
    
    return jsonify({
        "department_id": dept_id,
        "reports": reports_list,
        "count": len(reports_list)
    }), 200


dept_bp = Blueprint("dept_bp", __name__)

# Map front-end status to database values
STATUS_MAP = {
    "Just Reported": 0,
    "Ongoing": 1,
    "Resolved": 2,
    "Appeal": 3,
    "Error": 4
}

@dept_bp.route("/<int:dept_id>/<int:report_id>/status", methods=["PUT"])
def update_report_status(dept_id, report_id):
    data = request.get_json()
    new_status = data.get("issue_status")  # Expecting status text from front-end

    if not new_status or new_status not in STATUS_MAP:
        return jsonify({"error": "Invalid or missing status"}), 400

    report = Report.query.filter_by(report_id=report_id, department_id=dept_id).first()
    if not report:
        return jsonify({"error": "Report not found for this department"}), 404

    report.issue_status = STATUS_MAP[new_status]

    try:
        db.session.commit()
        return jsonify({
            "message": "Status updated successfully",
            "report_id": report.report_id,
            "new_status": new_status
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Database error", "details": str(e)}), 500

@dept_bp.route("/dept/<int:dept_id>/<int:report_id>/assign", methods=["POST"])
def assign_worker(dept_id, report_id):
    data = request.json
    phone = data.get("phone")

    if not phone:
        return jsonify({"error": "Phone number is required"}), 400

    # check if report exists under this dept
    report = Report.query.filter_by(report_id=report_id, department_id=dept_id).first()
    if not report:
        return jsonify({"error": "Report not found for this department"}), 404

    # get worker by phone number
    worker = Worker.query.filter_by(assign_to=phone).first()
    if not worker:
        return jsonify({"error": "Worker not found for given phone number"}), 404

    # check if already assigned
    existing_mapping = WorkerReportMapping.query.filter_by(worker_id=worker.worker_id, report_id=report_id).first()
    if existing_mapping:
        return jsonify({
            "message": "Worker already assigned",
            "mapping": existing_mapping.to_dict()
        }), 200

    # create new mapping
    mapping = WorkerReportMapping(worker_id=worker.worker_id, report_id=report_id)
    db.session.add(mapping)
    db.session.commit()

    return jsonify({
        "message": "Worker assigned successfully",
        "mapping": mapping.to_dict()
    }), 201


