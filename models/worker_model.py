from extensions import db

class Worker(db.Model):
    __tablename__ = "Worker"

    worker_id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    assign_to = db.Column(db.Text, nullable=False)  # stores the phone number the worker is linked to

    def to_dict(self):
        return {
            "worker_id": self.worker_id,
            "assigned_to": self.assign_to
        }
