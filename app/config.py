"""Configuração separada do código (Sommerville, cap. 25 — gerenciamento de configuração).

Todos os valores sensíveis ou dependentes de ambiente vêm de variáveis de ambiente.
Veja `.env.example` para a lista completa.
"""
import os

VERSAO = "1.0.0"


class Config:
    SECRET_KEY = os.environ.get("AVALIAMED_SECRET_KEY", "dev-inseguro-troque-em-producao")
    SQLALCHEMY_DATABASE_URI = os.environ.get("AVALIAMED_DATABASE_URL", "sqlite:///avaliamed.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LOG_LEVEL = os.environ.get("AVALIAMED_LOG_LEVEL", "INFO")
    TESTING = False


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "chave-de-teste"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
