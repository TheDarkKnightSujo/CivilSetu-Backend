# routes/worker_auth_routes.py
from flask import Blueprint, request, jsonify
from utils.otp_utils import generate_otp, send_otp_via_sms, verify_otp
from models.worker_model import Worker

worker_auth_bp = Blueprint("worker_auth", __name__)

@worker_auth_bp.route("/login/worker/send-otp", methods=["POST"])
def send_worker_otp():
    data = request.get_json()
    phone = data.get("phone")
    if not phone:
        return jsonify({"error": "Phone required"}), 400

    otp = generate_otp(phone)
    send_otp_via_sms(phone, otp)

    return jsonify({"message": "OTP sent"}), 200


@worker_auth_bp.route("/login/worker/verify-otp", methods=["POST"])
def verify_worker_otp():
    data = request.get_json()
    phone = data.get("phone")
    otp = data.get("otp")

    if not phone or not otp:
        return jsonify({"error": "Phone and OTP required"}), 400

    if not verify_otp(phone, otp):
        return jsonify({"error": "Invalid or expired OTP"}), 401

    worker = Worker.query.filter_by(assign_to=phone).first()
    if not worker:
        return jsonify({"error": "Worker not found"}), 404

    return jsonify({
        "message": "Login success",
        "worker": {
            "worker_id": worker.worker_id,
            "assign_to": worker.assign_to
        }
    }), 200
