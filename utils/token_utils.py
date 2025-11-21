from functools import wraps
from flask import request, jsonify
import jwt
from config import Config
from utils.jwt_blacklist import jwt_blacklist


def token_required(f):
    """Decorator to protect routes using JWT."""
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return jsonify({"error": "Authorization header missing"}), 401

        token = auth_header.split(" ")[1] if " " in auth_header else None
        if not token:
            return jsonify({"error": "Invalid token format"}), 401

        if token in jwt_blacklist:
            return jsonify({"error": "Token has been revoked"}), 401

        try:
            decoded = jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"])
            request.user = decoded
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401

        return f(*args, **kwargs)
    return decorated
