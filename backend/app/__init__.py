# backend/app/__init__.py

from flask import Flask

def create_app():
    app = Flask(__name__)
    
    # Register blueprints or routes here
    from .routes.api import api as api_blueprint
    app.register_blueprint(api_blueprint)

    return app