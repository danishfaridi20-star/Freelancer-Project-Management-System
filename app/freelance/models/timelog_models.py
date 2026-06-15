from app.extensions import db

from sqlalchemy.sql.schema import ForeignKey
class Timelog(db.Model):
    __tablename__ = "timelog"
    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey('task.id'), nullable=False)
    hours_spent = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date,nullable=False)
