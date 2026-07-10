from flask import Flask

from app.config import Config
from app.extensions import (
    bcrypt,
    cors,
    db,
    jwt,
    ma,
    migrate,
)
from app.models import User, Task 
from app.routes import auth_bp, task_bp 


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    ma.init_app(app)
    cors.init_app(app)
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)
    

    @app.route("/")
    def home():
        return {"message": "Authentication API is running"}

    
    return app