from bson import ObjectId
from flask import Flask
from flask_pymongo import PyMongo
from datetime import timedelta
from flask_login import login_user, logout_user, login_required, current_user, LoginManager 

mongo = PyMongo()


def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = '122345'
    app.config["MONGO_URI"] = "mongodb://localhost:27017/pneumonia"
    
    app.permanent_session_lifetime = timedelta(days=7)
    
    mongo.init_app(app)
    
    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')
    
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)
    
    from .model import User
    @login_manager.user_loader
    def load_user(user_id):
        return User.get(user_id)
    return app

