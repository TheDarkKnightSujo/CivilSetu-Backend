# # utils/otp_utils.py
# import random
# from datetime import datetime, timedelta
# from twilio.rest import Client
# from models.otp_model import OTP
# from extensions import db
# import os

# def generate_otp(phone):
#     otp = str(random.randint(100000, 999999))
#     expiry = datetime.utcnow() + timedelta(minutes=5)

#     # Upsert OTP
#     existing = OTP.query.filter_by(phone=phone).first()
#     if existing:
#         existing.otp = otp
#         existing.expires_at = expiry
#     else:
#         new_otp = OTP(phone=phone, otp=otp, expires_at=expiry)
#         db.session.add(new_otp)

#     db.session.commit()
#     return otp

# def send_otp_via_sms(phone, otp):
#     client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
#     client.messages.create(
#         body=f"Your OTP is {otp}. It will expire in 5 minutes.",
#         from_=os.getenv("TWILIO_PHONE"),
#         to=phone
#     )

# def verify_otp(phone, otp):
#     record = OTP.query.filter_by(phone=phone).first()
#     if record and record.is_valid(otp):
#         db.session.delete(record)  # one-time use
#         db.session.commit()
#         return True
#     return False

# utils/otp_utils.py
import random
from datetime import datetime, timedelta
from models.otp_model import OTP
from extensions import db

def generate_otp(phone):
    """Generate a 6-digit OTP and save/update it in the database."""
    otp = str(random.randint(100000, 999999))
    expiry = datetime.utcnow() + timedelta(minutes=5)

    # If OTP already exists for this phone, update it
    existing = OTP.query.filter_by(phone=phone).first()
    if existing:
        existing.otp = otp
        existing.expires_at = expiry
    else:
        new_otp = OTP(phone=phone, otp=otp, expires_at=expiry)
        db.session.add(new_otp)

    db.session.commit()

    # For testing, print OTP instead of sending SMS
    print(f"[DEBUG] OTP for {phone}: {otp}")
    return otp


def verify_otp(phone, otp):
    """Check if OTP matches and is not expired."""
    record = OTP.query.filter_by(phone=phone).first()

    if not record:
        return False  # no OTP found for this phone

    if record.is_valid(otp):
        # delete OTP after successful verification (one-time use)
        db.session.delete(record)
        db.session.commit()
        return True

    return False
