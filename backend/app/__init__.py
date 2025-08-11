# backend/app/__init__.py
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # DB config
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "postgresql://postgres:postgres@db:5432/fyrdb"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Init extensions
    db.init_app(app)
    CORS(app)

    # --- Register blueprints ---
    from .routes import auth  # import the module, not a symbol

    # Accept either name: `bp` (preferred) or legacy `auth_bp`
    bp = getattr(auth, "bp", None) or getattr(auth, "auth_bp", None)
    if bp is None:
        raise RuntimeError("auth blueprint not found (expected `bp` or `auth_bp`)")

    # Choose ONE of the two lines below (uncomment the one you want):
    # app.register_blueprint(bp, url_prefix="/api")   # -> /api/profile/login
    app.register_blueprint(bp)                         # -> /profile/login

    return app
