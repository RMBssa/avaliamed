"""Modelo de dados (ver docs/diagramas/modelo-dados.md)."""
from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from . import db, login_manager


def _agora():
    return datetime.now(timezone.utc)


class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"

    PACIENTE = "paciente"
    ADMIN = "admin"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(160), unique=True, nullable=False, index=True)
    senha_hash = db.Column(db.String(256), nullable=False)
    perfil = db.Column(db.String(20), nullable=False, default=PACIENTE)
    criado_em = db.Column(db.DateTime(timezone=True), default=_agora)

    avaliacoes = db.relationship("Avaliacao", back_populates="paciente", lazy="dynamic")

    # RN-01: a senha nunca é armazenada em texto puro.
    def definir_senha(self, senha: str) -> None:
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha: str) -> bool:
        return check_password_hash(self.senha_hash, senha)

    @property
    def is_admin(self) -> bool:
        return self.perfil == self.ADMIN


@login_manager.user_loader
def carregar_usuario(usuario_id):
    return db.session.get(Usuario, int(usuario_id))


class Medico(db.Model):
    __tablename__ = "medicos"
    __table_args__ = (db.UniqueConstraint("crm", "uf", name="uq_medico_crm_uf"),)

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    crm = db.Column(db.String(10), nullable=False)
    uf = db.Column(db.String(2), nullable=False)
    especialidade = db.Column(db.String(80), nullable=False, index=True)
    cidade = db.Column(db.String(80), nullable=False, index=True)
    criado_em = db.Column(db.DateTime(timezone=True), default=_agora)

    avaliacoes = db.relationship(
        "Avaliacao", back_populates="medico", lazy="dynamic", cascade="all, delete-orphan"
    )


class Avaliacao(db.Model):
    __tablename__ = "avaliacoes"
    # RN-05: um paciente avalia o mesmo médico no máximo uma vez.
    __table_args__ = (
        db.UniqueConstraint("paciente_id", "medico_id", name="uq_avaliacao_paciente_medico"),
    )

    PENDENTE = "pendente"
    APROVADA = "aprovada"
    REJEITADA = "rejeitada"

    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    medico_id = db.Column(db.Integer, db.ForeignKey("medicos.id"), nullable=False)
    nota_atendimento = db.Column(db.Integer, nullable=False)
    nota_pontualidade = db.Column(db.Integer, nullable=False)
    nota_explicacao = db.Column(db.Integer, nullable=False)
    comentario = db.Column(db.String(500), nullable=False, default="")
    status = db.Column(db.String(20), nullable=False, default=APROVADA)
    criado_em = db.Column(db.DateTime(timezone=True), default=_agora)
    atualizado_em = db.Column(db.DateTime(timezone=True), default=_agora, onupdate=_agora)

    paciente = db.relationship("Usuario", back_populates="avaliacoes")
    medico = db.relationship("Medico", back_populates="avaliacoes")

    @property
    def nota_geral(self) -> float:
        """RN-04: nota geral é a média dos três critérios."""
        return round(
            (self.nota_atendimento + self.nota_pontualidade + self.nota_explicacao) / 3, 2
        )
