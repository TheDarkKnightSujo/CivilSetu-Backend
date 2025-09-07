# models/otp_model.py
from extensions import db
from datetime import datetime, timedelta

class OTP(db.Model):
    __tablename__ = "OTP"

    id = db.Column(db.Integer, primary_key=True)
    phone = db.Column(db.String(20), nullable=False, unique=True)
    otp = db.Column(db.String(6), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)

    def is_valid(self, otp):
        return self.otp == otp and datetime.utcnow() < self.expires_at
