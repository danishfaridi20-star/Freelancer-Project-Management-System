from flask import request,jsonify
from app.extensions import db
from ..models.task_models import Task
from ..models.client_models import Client
from ..models.project_models import Project
from ..models.timelog_models import Timelog
from sqlalchemy import asc,desc,func
from flask import Blueprint
from functools import wraps
from app.freelance.utils import set_token



freelance_bp = Blueprint('freelance', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args,**kwargs):
        token=request.headers.get('Authorization')
        if not token or not token.startswith("Bearer"):
            return jsonify({"message":"invalid token"})
        token=token.split()[1]
        client=Client.query.filter(Client.token==token).first()
        print(client)
        if not client:
            return jsonify({"error":"Invalid token"})
        return f(*args,**kwargs,current_user=client)
    return decorated

@freelance_bp.route('/clientlogin',methods=["POST"])
def client_login():
    data=request.get_json()
    clients=Client.query.filter(Client.name==data["name"]).first()
    if clients and clients.password_hash == data["password_hash"]:
        set_token(clients)
        db.session.commit()
        return jsonify({"token":clients.token} )
    return jsonify({"message":"invalid"})
    
@freelance_bp.route('/clientlogout', methods=["GET"])
@token_required
def hybrid_logout(current_user):
    current_user.token=None
    db.session.commit()
    return jsonify({"message":"logout successfully"})
#################################################################################################################### 

#freelance
@freelance_bp.route('/gettask',methods=["GET"])                                         
@token_required
def get_task(current_user):
    user=[{
            "id":h.id,    
            "title":h.title,
            "description":h.description,
            "status":h.status,
            "project_id":h.project_id
    }
    
    for h in (Task.query.all())
    ]
    return jsonify(user)

@freelance_bp.route('/posttask',methods=["POST"])
@token_required
def post_task(current_user):
    data=request.get_json()
    users=Task(title=data["title"],description=data["description"],status=data["status"]
               ,project_id=data["project_id"])
    db.session.add(users)
    db.session.commit()
    return jsonify({"message":"task posted successfully"})

@freelance_bp.route('/puttask/<int:id>',methods=["PUT"])
@token_required
def put_task(id,current_user):
      user=Task.query.get(id)
      data=request.get_json()
      if data:
          user.title=data.get("title",user.title)
          user.description=data.get("description",user.description)
          user.status=data.get("status",user.status)
          user.project_id=data.get("project_id",user.project_id)
          db.session.commit()
          return jsonify({"message":"task updated successfully"})
      return jsonify({"message": "No data provided"})

@freelance_bp.route('/deltask/<int:id>',methods=["DELETE"])  
@token_required        
def del_task(id,current_user):
    result=Task.query.get(id)
    db.session.delete(result)
    db.session.commit()
    return jsonify({"message":"task deleted succesfuly"})
#################################################################################################################
#client
@freelance_bp.route('/getclient',methods=["GET"])
def get_client():
    cams=[
        {
        "id":f.id,
        "name":f.name,
        "email":f.email,
        "password_hash":f.password_hash,
        "phone_number":f.phone_number,
        "company":f.company
        
    }for f in (Client.query.all())
    ]
    return jsonify(cams)


@freelance_bp.route('/postclient',methods=["POST"])
def post_client():
    reck=request.get_json()
    kite=Client(name=reck["name"],email=reck["email"],password_hash=reck["password_hash"],phone_number=reck["phone_number"],company=reck["company"])
    db.session.add(kite)
    db.session.commit()
    return jsonify({"message":"data posted successfully"})

@freelance_bp.route('/putclient/<int:id>',methods=["PUT"])
@token_required
def put_client(id,current_user):
    cat=Client.query.get(id)
    dataa=request.get_json()
    if cat:
        cat.name=dataa.get('name',cat.name)
        cat.email=dataa.get('email',cat.email)
        cat.password_hash=dataa.get('password_hash',cat.password_hash)
        cat.phone_number=dataa.get('phone_number',cat.phone_number)
        cat.company=dataa.get('company',cat.company)
        db.session.commit()
        return jsonify({"message":"client updated"})
    return jsonify({"message":"NOT FOUND"})


@freelance_bp.route('/delclient/<int:id>',methods=["DELETE"])
@token_required
def dele_client(id,current_user):
    result=Client.query.get(id)
    db.session.delete(result)
    db.session.commit()
    return jsonify({"message":"client deleted succesfuly"})

#############################################################################################################
#project
@freelance_bp.route('/getproject',methods=["GET"])
@token_required
def get_project(current_user):
    data=[
        {                                                       #id #project_name #client_id #deadline
        "id":g.id,
        "project_name":g.project_name,
        "client_id":g.client_id,
        "deadline":g.deadline

    }
    for g in (Project.query.all())
    ]

    return jsonify(data)

@freelance_bp.route('/postproject',methods=["POST"])
@token_required
def post_project(current_user):
    data=request.get_json()
    project=Project(project_name=data["project_name"],client_id=data["client_id"],deadline=data["deadline"])
    db.session.add(project)
    db.session.commit()
    return jsonify({"message":"project data posted succesfully"})
                                                                                                                               
@freelance_bp.route('/putproject/<int:id>',methods=["PUT"])  
@token_required
def put_project(id,current_user):
    user=Project.query.get(id)
    data=request.get_json()
    if user:
        user.project_name=data.get("project_name",user.project_name)
        user.client_id=data.get("client_id",user.client_id)
        user.deadline=data.get("deadline",user.deadline)
        db.session.commit()
        return jsonify({"message":"project updated successfully"})
    return jsonify({"NOT UPDATED"})

@freelance_bp.route('/delproject/<int:id>',methods=["DELETE"])  
@token_required        
def del_client(id,current_user):
    result=Project.query.get(id)
    db.session.delete(result)
    db.session.commit()
    return jsonify({"message":"client deleted succesfuly"})

################################################################################################################
#timelog
@freelance_bp.route('/gettimelog',methods=["GET"])
@token_required
def get_timelog(current_user):
    data=[{
        "id": value.id,
        "task_id":value.task_id,
        "hours_spent":value.hours_spent,
        "date":value.date
    }for value in (Timelog.query.all())
    ] 
    return jsonify(data)




@freelance_bp.route('/posttimelog',methods=["POST"])
@token_required
def post_timelog(current_user):
    data=request.get_json()
    users=Timelog(task_id=data["task_id"],hours_spent=data["hours_spent"],date=data["date"])
    db.session.add(users)
    db.session.commit()
    return jsonify({"message":"timelog posted successfully"})


@freelance_bp.route('/puttimelog/<int:id>',methods=["PUT"])
@token_required
def put_timelog(id,current_user):
    user=Timelog.query.get(id)
    data=request.get_json()
    if data:
        user.task_id=data.get("task_id",user.task_id)
        user.hours_spent=data.get("hours_spent",user.hours_spent)
        user.date=data.get("date",user.date)
        db.session.commit()
        return jsonify({"message":"timelog updated successfully"})
    return jsonify({"NOT UPDATED"})

@freelance_bp.route('/deltimelog/<int:id>',methods=["DELETE"])  
@token_required        
def del_timelog(id,current_user):
    result=Timelog.query.get(id)
    db.session.delete(result)
    db.session.commit()
    return jsonify({"message":"timelog deleted succesfuly"})

############################################################################################################

@freelance_bp.route('/getclients/<string:name>',methods=["GET"])
@token_required
def client_name(name,current_user):
    data=[{
        "id":q.id,
        "project_name":q.project_name,
        "client_id":q.client_id,
        "deadline":q.deadline,
        "name":q.name,
        "company":q.company
    }
    for q in (db.session.query(Project.id,Project.project_name,Project.client_id,Project.deadline,Client.name,Client.company).join(Client,Client.id==Project.client_id)).filter(Client.name==name).all()
    ]
    return jsonify(data)

@freelance_bp.route('/getstask',methods=["GET"])
@token_required
def gets_task(current_user):
    tasks=[{
        "id":data.id,    
        "title":data.title,
        "description":data.description,
        "status":data.status,
        "project_id":data.project_id,
        "project_name":data.project_name,
        "client_id":data.client_id,
        "deadline":data.deadline,
        "name":data.name,
        "company":data.company
    }for data in(db.session.query(Task.id,Task.title,Task.description,Task.status,Task.project_id,Project.project_name,Project.client_id,Project.deadline,Client.name,Client.company).join(Project,Project.id==Task.project_id).join(Client,Client.id==Project.client_id)).all() #.filter(Project.project_name == project_name).all()
    ]
    return jsonify(tasks)



@freelance_bp.route('/gettimelogs',methods=["GET"])
@token_required
def gets_timelog(current_user):
    time=[
        {
        "id":value.id,
        "task_id":value.task_id,
        "hours_spent":value.hours_spent,
        "date":value.date,
        "title":value.title,
        "description":value.description,
        "status":value.status,
        "project_name":value.project_name,
        "deadline":value.deadline,
        "name":value.name,
        "company":value.company
    }for value in(db.session.query(Timelog.id,Timelog.task_id,Timelog.hours_spent,Timelog.date,Task.title,Task.description,Task.status,Project.project_name,Project.deadline,Client.name,Client.company).join(Task,Task.id==Timelog.task_id).join(Project,Project.id==Task.project_id).join(Client,Client.id==Project.client_id)).all()
    ]
    return jsonify(time)
###################################################################################################################

@freelance_bp.route('/alltask',methods=["GET"])
@token_required
def gets_alltask(current_user):
    asap=request.args.get("status")
    results=request.args.get("project_name")
    tasks=[{
        "id":data.id,    
        "title":data.title,
        "description":data.description,
        "status":data.status,
        "project_id":data.project_id,
        "project_name":data.project_name                                                                           
    }for data in(db.session.query(Task.id,Task.title,Task.description,Task.status,Task.project_id,Project.project_name,)).join(Project,Project.id==Task.project_id).filter(Task.status==asap).filter(Project.project_name==results).all()
    ]
    return jsonify(tasks)

###################################################################################################################
@freelance_bp.route('/allprojectascdeadline',methods=["GET"])
@token_required
def get_allproject(current_user):
    pro=request.args.get("client_name")
    data=[
        {
        "id":q.id,
        "project_name":q.project_name,
        "client_id":q.client_id,
        "deadline":q.deadline,
        "name":q.name
        
    }for q in (db.session.query(Project.id,Project.project_name,Project.client_id,Project.deadline,Client.name).join(Client,Client.id==Project.client_id).filter(Client.name==pro).order_by(asc(Project.deadline))).all()
    ]
    return jsonify(data)

##################################################################################################################
@freelance_bp.route('/allprojectdescdeadline',methods=["GET"])
@token_required
def get_allprojects(current_user):
    proj=request.args.get("client_name")
    data=[
        {
        "id":j.id,
        "project_name":j.project_name,
        "client_id":j.client_id,
        "deadline":j.deadline,
        "name":j.name
        
    }for j in (db.session.query(Project.id,Project.project_name,Project.client_id,Project.deadline,Client.name).join(Client,Client.id==Project.client_id).filter(Client.name==proj).order_by(desc(Project.deadline))).all()
    ]
    return jsonify(data)

#############################################################################################################3####

@freelance_bp.route('/tasksummary', methods=["GET"])
@token_required
def task_summary(current_user):
    par=request.args.get('project_name')
    response={"in_progress":[],"completed":[],"pending":[]}
    tsk={"pending":0,
         "in_progress":0,
         "completed":0}
    tasks=(db.session.query(Task.id,Task.title,Task.description,Task.status,Task.project_id,Project.project_name,)).join(Project,Project.id==Task.project_id).filter(Project.project_name==par).all()
    print(tasks)
    # for t in tasks:
    #     print(t.status)
    # return "1"
    for task in tasks:
        d={}
        if task.status == "pending":
            tsk[task.status]+=1
            d["task_summary"]=task.description
            d["name"]=task.title
            response[task.status].append(d)

        elif task.status == "in_progress":
            tsk[task.status]+=1
            d["task_summary"]=task.description
            d["name"]=task.title
            response[task.status].append(d)
        elif task.status == "completed":
            tsk[task.status]+=1
            d["task_summary"]=task.description
            d["name"]=task.title
            response[task.status].append(d)
    return jsonify({"response":response,
                    "project_name":par,
                    "count":tsk})
########################################################################################################3##########

@freelance_bp.route('/taskhours', methods=["GET"])
@token_required
def get_task_hours(current_user):
    pri=request.args.get("project_name")
    data=[{
        "title":j.title,
        "project_name":j.project_name,
        "hours_spent":j.hours_spent
    }for j in (db.session.query(Task.title,Project.project_name,Timelog.hours_spent).join(Task,Task.id==Timelog.task_id).join(Project, Project.id == Task.project_id)).filter(Project.project_name==pri)
    ]
    return jsonify(data)

@freelance_bp.route('/topclients', methods=["GET"])
@token_required
def get_topclients(current_user):
     lesson=[{
         "name":y.name,
         "client_id":y.client_id,
         "project_name":y.project_name
     }for y in (db.session.query(Client.name, Project.client_id,Project.project_name)).join(Project, Project.client_id==Client.id).group_by(Client.name,Project.client_id,Project.project_name).order_by(desc(func.count(Project.id))).limit(3).all()
     ]
     return jsonify(lesson)
                                                 #client ka name,project_name,project ki cleint_id


 ##############################################################################################################

@freelance_bp.route('/timelogs', methods=["GET"])
@token_required
def get_timelogs_by_date(current_user):
    start = request.args.get("start")
    end = request.args.get("end")
    data = [{
        "id": data.id,
        "title": data.title,
        "description": data.description,
        "status": data.status,
        "task_id": data.task_id,
        "hours_spent": data.hours_spent,
        "date": data.date
    } for data in db.session.query(Task.id, Task.title, Task.description, Task.status,Timelog.task_id, Timelog.hours_spent, Timelog.date).join(Timelog, Timelog.task_id == Task.id).filter(Timelog.date.between(start, end)).all()
    ]
    return jsonify(data)

    