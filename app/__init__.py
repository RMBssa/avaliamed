"""Fábrica da aplicação AvaliaMed.

Arquitetura em camadas (ADR-001):
    rotas (apresentação)  ->  servicos (regras de negócio)  ->  repositorios (persistência)  ->  models
"""
import logging
from datetime import timedelta, timezone

from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

from .config import VERSAO, Config, resolver_secret_key

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Entre na sua conta para continuar."


FUSO_BRASILIA = timezone(timedelta(hours=-3), "BRT")  # sem horário de verão desde 2019


def data_local(valor, formato="%d/%m/%Y"):
    """Converte um datetime UTC (com ou sem tzinfo, o SQLite descarta) para Brasília."""
    if valor is None:
        return ""
    if valor.tzinfo is None:
        valor = valor.replace(tzinfo=timezone.utc)
    return valor.astimezone(FUSO_BRASILIA).strftime(formato)


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config["SECRET_KEY"] = resolver_secret_key(app.config)

    logging.basicConfig(
        level=app.config["LOG_LEVEL"],
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )

    db.init_app(app)
    login_manager.init_app(app)

    from .rotas.admin import bp as admin_bp
    from .rotas.auth import bp as auth_bp
    from .rotas.medicos import bp as medicos_bp
    from .rotas.saude import bp as saude_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(medicos_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(saude_bp)

    @app.context_processor
    def injeta_versao():
        return {"versao": VERSAO}

    # DEF-03: datas são gravadas em UTC e devem ser exibidas no horário de Brasília.
    app.add_template_filter(data_local, "data_local")

    from .seed import registrar_comandos

    registrar_comandos(app)

    with app.app_context():
        db.create_all()

    app.logger.info("AvaliaMed %s iniciado", VERSAO)
    return app
