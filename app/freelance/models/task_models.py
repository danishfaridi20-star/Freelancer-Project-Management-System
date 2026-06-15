from app.extensions import db

from sqlalchemy.sql.schema import ForeignKey
class Task(db.Model):
    __tablename__="task"
    id=db.Column(db.Integer,primary_key=True)
    title= db.Column(db.String(255),unique=True,nullable=False)       
    description= db.Column(db.Text)
    status= db.Column(db.String(255),nullable=False)
    project_id=db.Column(db.Integer,ForeignKey('project.id'),nullable=False)