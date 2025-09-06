import uuid
from extensions import db
from sqlalchemy.dialects.postgresql import UUID

class WorkerReportMapping(db.Model):
    __tablename__ = "WorkerReportMapping"

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    worker_id = db.Column(db.BigInteger, db.ForeignKey("worker.worker_id"), nullable=False)
    report_id = db.Column(UUID(as_uuid=True), db.ForeignKey("report.report_id"), nullable=False)

    # Relationships (optional, but useful if you want joined queries)
    worker = db.relationship("Worker", backref="assigned_reports", lazy=True)
    report = db.relationship("Report", backref="assigned_workers", lazy=True)

    def to_dict(self):
        return {
            "id": str(self.id),
            "worker_id": self.worker_id,
            "report_id": str(self.report_id),
        }
