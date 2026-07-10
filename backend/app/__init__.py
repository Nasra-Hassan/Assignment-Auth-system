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


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    ma.init_app(app)
    cors.init_app(app)

    @app.route("/")
    def home():
        return {"message": "Authentication API is running"}

    return app