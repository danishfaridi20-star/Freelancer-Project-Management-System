from app.extensions import db

class Client(db.Model):
    __tablename__="client"
    id=db.Column(db.Integer,primary_key=True)
    name= db.Column(db.String(255),nullable=False)
    email=db.Column(db.String(255),unique=True,nullable=False) 
    password_hash=db.Column(db.String(255),unique=True,nullable=False)        
    company=db.Column(db.String(255),unique=True,nullable=False)
    phone_number=db.Column(db.String(255),unique=True,nullable=False)
    token=db.Column(db.String(255),unique=True)
    