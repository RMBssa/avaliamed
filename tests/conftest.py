import pytest

from app import create_app, db
from app import servicos
from app.config import TestConfig
from app.models import Usuario


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def paciente(app):
    return servicos.cadastrar_paciente("Maria Souza", "maria@teste.com", "senhaForte1")


@pytest.fixture
def outro_paciente(app):
    return servicos.cadastrar_paciente("João Lima", "joao@teste.com", "senhaForte2")


@pytest.fixture
def admin(app):
    usuario = Usuario(nome="Admin", email="admin@teste.com", perfil=Usuario.ADMIN)
    usuario.definir_senha("adminSenha1")
    db.session.add(usuario)
    db.session.commit()
    return usuario


@pytest.fixture
def medico(app):
    return servicos.cadastrar_medico("Dra. Ana Ribeiro", "12345", "DF", "Cardiologia", "Brasília")


def login(client, email, senha):
    return client.post("/login", data={"email": email, "senha": senha}, follow_redirects=True)
