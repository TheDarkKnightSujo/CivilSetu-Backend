from flask import Blueprint, jsonify
from extensions import db
from models.worker_model import Worker
from models.worker_report_mapping_model import WorkerReportMapping
from models.report_model import Report

worker_bp = Blueprint("worker", __name__)

@worker_bp.route("/worker/<int:worker_id>", methods=["GET"])
def get_worker_reports(worker_id):
    # check if worker exists
    worker = Worker.query.get(worker_id)
    if not worker:
        return jsonify({"error": "Worker not found"}), 404

    # get all mappings for this worker
    mappings = WorkerReportMapping.query.filter_by(worker_id=worker_id).all()

    if not mappings:
        return jsonify({
            "worker_id": worker_id,
            "reports": []
        }), 200

    # collect all reports from the mappings
    report_ids = [m.report_id for m in mappings]
    reports = Report.query.filter(Report.report_id.in_(report_ids)).all()

    return jsonify({
        "worker_id": worker_id,
        "reports": [r.to_dict() for r in reports]
    }), 200
