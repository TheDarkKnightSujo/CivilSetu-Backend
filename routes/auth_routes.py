# routes/auth_routes.py
from flask import Blueprint, request, jsonify
from utils.otp_utils import generate_otp, send_otp_via_sms, verify_otp
from models.users_model import User
from extensions import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login/send-otp", methods=["POST"])
def send_user_otp():
    data = request.get_json()
    phone = data.get("phone")
    if not phone:
        return jsonify({"error": "Phone required"}), 400

    otp = generate_otp(phone)
    send_otp_via_sms(phone, otp)

    return jsonify({"message": "OTP sent"}), 200


@auth_bp.route("/login/verify-otp", methods=["POST"])
def verify_user_otp():
    data = request.get_json()
    phone = data.get("phone")
    otp = data.get("otp")

    if not phone or not otp:
        return jsonify({"error": "Phone and OTP required"}), 400

    if not verify_otp(phone, otp):
        return jsonify({"error": "Invalid or expired OTP"}), 401

    # get or create user
    user = User.query.filter_by(phone=phone).first()
    if not user:
        user = User(phone=phone, name="New User")
        db.session.add(user)
        db.session.commit()

    return jsonify({"message": "Login success", "user": user.to_dict()}), 200
