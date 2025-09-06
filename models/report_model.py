from extensions import db

class Report(db.Model):
    __tablename__ = "report"

    report_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, nullable=False)
    issue_id = db.Column(db.Integer, nullable=False)
    pincode = db.Column(db.String(10), nullable=False)
    issue_status = db.Column(db.Integer, default=0)  # 0 = just reported
    geotag = db.Column(db.String(255))
    image = db.Column(db.String(255))  # store URL/path
    description = db.Column(db.Text)
    counter = db.Column(db.Integer, default=0)
    department_id = db.Column(db.Integer)
    resolved_image = db.Column(db.String(255))  # after resolved

    def to_dict(self):
        return {
            "report_id": self.report_id,
            "user_id": self.user_id,
            "issue_id": self.issue_id,
            "pincode": self.pincode,
            "issue_status": self.issue_status,
            "geotag": self.geotag,
            "image": self.image,
            "description": self.description,
            "counter": self.counter,
            "department_id": self.department_id,
            "resolved_image": self.resolved_image,
        }
