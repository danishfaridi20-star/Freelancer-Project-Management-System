from flask import Flask
from app.extensions import db
from app.users.routes.user_routes import users_bp
from app.freelance.routes.freelance_routes import freelance_bp




def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI']='postgresql://postgres:123@localhost:5432/freelancer_db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False

    # Initialize extensions
   

    

    # Register blueprints
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(freelance_bp, url_prefix='/api/freelance')
    
    db.init_app(app)

    for rule in app.url_map.iter_rules():
        print(f'{rule.endpoint}:{rule.methods} --> {rule.rule}')

    return app
