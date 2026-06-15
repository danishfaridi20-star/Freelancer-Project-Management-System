from app.extensions import db

from sqlalchemy.sql.schema import ForeignKey
class Project(db.Model):
    __tablename__="project"
    id=db.Column(db.Integer,primary_key=True) 
    project_name=db.Column(db.String(255),nullable=False)
    client_id=db.Column(db.Integer,ForeignKey('client.id'),nullable=False)
    deadline=db.Column(db.Date,nullable=False)