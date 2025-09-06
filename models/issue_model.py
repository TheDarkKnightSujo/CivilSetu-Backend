# backend/models/issue_models.py
from extensions import db

class Issue(db.Model):
    __tablename__ = "issue"

    issue_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    description = db.Column(db.Text, nullable=False)
    tag = db.Column(db.String(100), nullable=False)  # e.g. pothole, garbage, streetlight
    department_id = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "issue_id": self.issue_id,
            "description": self.description,
            "tag": self.tag,
            "department_id": self.department_id,
        }
