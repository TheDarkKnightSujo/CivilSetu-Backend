# backend/models/department_models.py
from extensions import db

class Department(db.Model):
    __tablename__ = "department"

    department_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255), nullable=False, unique=True)

    def to_dict(self):
        return {
            "department_id": self.department_id,
            "name": self.name,
        }
