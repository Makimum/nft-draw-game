# backend/app/routes/auth.py
from datetime import datetime, timedelta
from decimal import Decimal
from flask import Blueprint, request, jsonify

from ..models import db, User

# Keep the blueprint name consistent with how you register it in create_app()
bp = Blueprint("auth", __name__)

@bp.post("/profile/login")
def login():
    # Be tolerant to bad/missing JSON
    data = request.get_json(silent=True) or {}

    telegram_id = data.get("telegram_id")
    nickname = data.get("nickname")

    if telegram_id is None or telegram_id == "":
        return jsonify({"error": "telegram_id required"}), 400

    # IMPORTANT: store & compare as string to match your DB column type
    telegram_id = str(telegram_id)

    user = User.query.filter_by(telegram_id=telegram_id).first()
    now = datetime.utcnow()
    granted = False  # whether faucet was granted this request

    if user is None:
        user = User(
            telegram_id=telegram_id,
            nickname=nickname or f"user{telegram_id}",
            fyr_balance=Decimal("10"),
            last_login=now,
        )
        db.session.add(user)
        granted = True
    else:
        # Grant 10 FYR once per 24h
        if user.last_login is None or (now - user.last_login) >= timedelta(hours=24):
            user.fyr_balance = (user.fyr_balance or Decimal("0")) + Decimal("10")
            user.last_login = now
            granted = True
        # Optionally update nickname if provided
        if nickname:
            user.nickname = nickname

    db.session.commit()

    return jsonify(
        {
            "id": user.id,
            "telegram_id": user.telegram_id,
            "nickname": user.nickname,
            "fyr_balance": str(user.fyr_balance),  # keep Decimal precise in JSON
            "granted": granted,
            "last_login": user.last_login.isoformat() + "Z",
        }
    )

