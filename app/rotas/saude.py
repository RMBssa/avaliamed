"""Verificação de saúde (Ficha 4 e Ficha 8: log e health check)."""
from flask import Blueprint, jsonify
from sqlalchemy import text

from .. import db
from ..config import VERSAO

bp = Blueprint("saude", __name__)


@bp.route("/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        banco = "ok"
    except Exception:  # pragma: no cover - depende de falha real de infraestrutura
        banco = "erro"
    codigo = 200 if banco == "ok" else 503
    return jsonify(status="ok" if banco == "ok" else "degradado", banco=banco, versao=VERSAO), codigo
