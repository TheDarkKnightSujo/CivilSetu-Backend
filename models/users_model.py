import uuid
from sqlalchemy.dialects.postgresql import UUID
from extensions import db

class User(db.Model):
    __tablename__ = "app_user"

    user_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String, nullable=False)
    phone = db.Column(db.String, nullable=False)

    def to_dict(self):
        return {
            "user_id": str(self.user_id),  # convert UUID to string for JSON
            "name": self.name,
            "phone": self.phone,
        }
