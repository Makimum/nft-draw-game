from datetime import datetime
from . import db


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    telegram_id = db.Column(db.String(64), unique=True, nullable=False)
    nickname = db.Column(db.String(255))
    fyr_balance = db.Column(db.Numeric, default=0)
    last_login = db.Column(db.DateTime(timezone=True))

    assets = db.relationship('Asset', back_populates='owner')


class Asset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    level = db.Column(db.Integer, default=0)
    png_path = db.Column(db.String(255))

    owner = db.relationship('User', back_populates='assets')
