"""Configuração separada do código (Sommerville, cap. 25 — gerenciamento de configuração).

Todos os valores sensíveis ou dependentes de ambiente vêm de variáveis de ambiente.
Veja `.env.example` para a lista completa.

DEF-06 / ADR-005: não existe SECRET_KEY padrão no código. Ver `resolver_secret_key`.
"""
import logging
import os
import secrets

VERSAO = "1.0.0"

log = logging.getLogger(__name__)


class SegredoAusenteError(RuntimeError):
    """Produção sem AVALIAMED_SECRET_KEY definida."""


class Config:
    SECRET_KEY = None  # resolvida em tempo de execução por resolver_secret_key()
    SQLALCHEMY_DATABASE_URI = os.environ.get("AVALIAMED_DATABASE_URL", "sqlite:///avaliamed.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LOG_LEVEL = os.environ.get("AVALIAMED_LOG_LEVEL", "INFO")
    TESTING = False


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "chave-de-teste"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


def resolver_secret_key(config: dict) -> str:
    """Define a chave que assina o cookie de sessão.

    1. Já definida na classe de configuração (testes)   -> usa.
    2. Variável AVALIAMED_SECRET_KEY definida              -> usa.
    3. AVALIAMED_ENV=producao sem a variável               -> recusa subir.
    4. Desenvolvimento sem a variável                     -> gera chave aleatória por processo
       (ninguém a conhece; as sessões expiram ao reiniciar) e registra um aviso.
    """
    if config.get("SECRET_KEY"):
        return config["SECRET_KEY"]
    chave = os.environ.get("AVALIAMED_SECRET_KEY")
    if chave:
        return chave
    if os.environ.get("AVALIAMED_ENV", "desenvolvimento").lower() == "producao":
        raise SegredoAusenteError(
            "AVALIAMED_SECRET_KEY é obrigatória com AVALIAMED_ENV=producao. "
            'Gere uma com: python -c "import secrets; print(secrets.token_hex(32))"'
        )
    log.warning("AVALIAMED_SECRET_KEY não definida: usando chave aleatória temporária (desenvolvimento).")
    return secrets.token_hex(32)
