from flask import request,jsonify
from app.extensions import db
from ..models.user_models import User
from functools import wraps
from flask import Blueprint
from app.users.utils import set_token


users_bp = Blueprint('users', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args,**kwargs):
        token=request.headers.get('Authorization')
        if not token or not token.startswith("Bearer"):
            return jsonify({"message":"invalid token"})
        token=token.split()[1]
        user=User.query.filter(User.token==token).first()
        print(user)
        if not user:
            return jsonify({"error":"Invalid token"})
        return f(*args,**kwargs,current_user=user)
    return decorated

@users_bp.route('/userlogin',methods=["POST"])
def hybrid_login():
    data=request.get_json()
    user=User.query.filter(User.user_name==data["user_name"]).first()
    if user and user.password_hash == data["password_hash"]:
        set_token(user)
        db.session.commit()
        return jsonify({"token":user.token} )
    return jsonify({"message":"invalid"})
    
@users_bp.route('/userlogout', methods=["GET"])
@token_required
def hybrid_logout(current_user):
    current_user.token=None
    db.session.commit()
    return jsonify({"message":"logout successfully"})
############################################################################################################

@users_bp.route('/postsuser',methods=["POST"])
def posts_user():
    data=request.get_json()
    users=User(user_name=data['user_name'],email=data['email'],password_hash=data['password_hash'],phone_number=data["phone_number"])
    db.session.add(users)
    db.session.commit()
    return jsonify({"message":"user posted successfully "})


@users_bp.route('/putsuser/<int:id>',methods=["PUT"])
@token_required
def put_user(current_user):
    user=User.query.get(id)
    data=request.get_json()
    user.user_name=data.get('user_name',user.user_name)
    user.email=data.get('email',user.email)
    user.password_hash=data.get('passwords_hash')
    db.session.commit()
    return jsonify({"message":"updated successfully"})                        


@users_bp.route('/getsusers',methods=["GET"])
def get_user():
    users=[
        {    
            "id":s.id,
            "user_name":s.user_name,
            "email":s.email,
            "password_hash":s.password_hash,
            "phone_number":s.phone_number

        } for s in (User.query.all())
    ]
    return jsonify(users)

@users_bp.route('/getuser/<int:id>',methods=["GET"])
@token_required
def get_users(id,current_user):
    answer=[{
            "id":d.id,
            "user_name":d.user_name,
            "email":d.email,
            "password_hash":d.password_hash,
            "phone_number":d.phone_number
            }
            for d in User.query.filter(User.id==id).all()
    ]
    if answer:
        print(answer)
        return jsonify(answer)
    return "NOT FOUND"

@users_bp.route('/deluser/<int:id>',methods=["DELETE"])
@token_required
def del_user(id,current_user):
    result=User.query.get(id)
    db.session.delete(result)
    db.session.commit()
    return ({"message":"user deleted"})
