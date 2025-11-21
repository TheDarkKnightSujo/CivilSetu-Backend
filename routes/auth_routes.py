# routes/auth_routes.py
# from flask import Blueprint, request, jsonify
# from utils.otp_utils import generate_otp, verify_otp
# from models.users_model import User
# from extensions import db
from flask import Blueprint, request, jsonify
from utils.token_utils import token_required
from utils.otp_utils import generate_otp, verify_otp
from models.users_model import User
from extensions import db
import jwt
from datetime import datetime, timedelta
from config import Config
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login/send-otp", methods=["POST"])
def send_user_otp():
    data = request.get_json()
    phone = data.get("phone")
    if not phone:
        return jsonify({"error": "Phone required"}), 400

    # generate OTP and store it in DB; prints OTP to console for testing
    otp = generate_otp(phone)

    # No need to call send_otp_via_sms anymore
    # print statement inside generate_otp will show the OTP

    return jsonify({"message": "OTP sent"}), 200

@auth_bp.route("/login/verify-otp", methods=["POST"])
def verify_user_otp():
    data = request.get_json()
    phone = data.get("phone")
    otp = data.get("otp")

    if not phone or not otp:
        return jsonify({"error": "Phone and OTP required"}), 400

    # Verify OTP
    if not verify_otp(phone, otp):
        return jsonify({"error": "Invalid or expired OTP"}), 400

    # Check if user exists, else create one
    user = User.query.filter_by(phone=phone).first()
    if not user:
        user = User(phone=phone, name="New User")
        db.session.add(user)
        db.session.commit()

    # Generate JWT token valid for 1 day
    payload = {
        "user_id": str(user.user_id),
        "phone": user.phone,
        "exp": datetime.utcnow() + timedelta(days=1)
    }
    token = jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

    return jsonify({
        "message": "OTP verified successfully",
        "token": token,
        "user": {
            "user_id": str(user.user_id),
            "name": user.name,
            "phone": user.phone
        }
    }), 200

# Simple in-memory blacklist (can be Redis/DB for production)
from utils.jwt_blacklist import jwt_blacklist


@auth_bp.route("/logout", methods=["POST"])
def logout_user():
    """Invalidate the user's JWT token."""
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return jsonify({"error": "Authorization header missing"}), 401

    token = auth_header.split(" ")[1] if " " in auth_header else None
    if not token:
        return jsonify({"error": "Invalid token format"}), 401

    # Decode to extract jti (unique token ID)
    try:
        decoded = jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"])
        jwt_blacklist.add(token)
        return jsonify({"message": "Logged out successfully"}), 200
    except jwt.ExpiredSignatureError:
        return jsonify({"error": "Token expired"}), 400
    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid token"}), 400

# @auth_bp.route("/login/verify-otp", methods=["POST"])
# def verify_user_otp():
#     data = request.get_json()
#     phone = data.get("phone")
#     otp = data.get("otp")

#     if not phone or not otp:
#         return jsonify({"error": "Phone and OTP required"}), 400

#     # 1️⃣ Verify OTP from OTP table
#     if not verify_otp(phone, otp):
#         return jsonify({"error": "Invalid or expired OTP"}), 401

#     # 2️⃣ Get or create user by phone
#     user = User.query.filter_by(phone=phone).first()
#     if not user:
#         user = User(phone=phone, name="New User")
#         db.session.add(user)
#         db.session.commit()

#     # 3️⃣ Generate JWT token (valid 24h)
#     payload = {
#         "user_id": str(user.user_id),  # UUID -> string
#         "phone": user.phone,
#         "exp": datetime.utcnow() + timedelta(hours=24)
#     }
#     token = jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

#     # 4️⃣ Return token + user info
#     return jsonify({
#         "message": "Login success",
#         "user": user.to_dict(),
#         "token": token
#     }), 200


# @auth_bp.route("/login/verify-otp", methods=["POST"])
# def verify_user_otp():
#     data = request.get_json()
#     phone = data.get("phone")
#     otp = data.get("otp")

#     if not phone or not otp:
#         return jsonify({"error": "Phone and OTP required"}), 400

#     if not verify_otp(phone, otp):
#         return jsonify({"error": "Invalid or expired OTP"}), 401

#     # get or create user
#     user = User.query.filter_by(phone=phone).first()
#     if not user:
#         user = User(phone=phone, name="New User")
#         db.session.add(user)
#         db.session.commit()

#     return jsonify({"message": "Login success", "user": user.to_dict()}), 200