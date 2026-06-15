from app.extensions import db


class User(db.Model):
    __tablename__="user"
    id= db.Column(db.Integer,primary_key=True)
    user_name= db.Column(db.String(255),unique=True,nullable=False)
    email=db.Column(db.String(255),unique=True,nullable=False)
    phone_number=db.Column(db.String(255),unique=True,nullable=False)
    password_hash=db.Column(db.String(255),unique=True,nullable=False)
    token=db.Column(db.String(255),unique=True)
