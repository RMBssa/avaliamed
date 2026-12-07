"""Camada de persistência: único ponto que conhece SQLAlchemy/consultas.

Trocar o banco (ex.: SQLite -> PostgreSQL) não altera serviços nem rotas (ADR-001, ADR-002).
"""
from sqlalchemy import func, or_

from . import db
from .models import Avaliacao, Medico, Usuario


# ---------- Usuários ----------
def buscar_usuario_por_email(email: str):
    return Usuario.query.filter_by(email=email).first()


def salvar(obj):
    db.session.add(obj)
    db.session.commit()
    return obj


def excluir(obj):
    db.session.delete(obj)
    db.session.commit()


# ---------- Médicos ----------
def buscar_medico(medico_id: int):
    return db.session.get(Medico, medico_id)


def buscar_medico_por_crm(crm: str, uf: str):
    return Medico.query.filter_by(crm=crm, uf=uf).first()


def listar_medicos_com_media(termo: str = "", especialidade: str = "", cidade: str = ""):
    """Retorna lista de tuplas (medico, media, total) com média só de avaliações aprovadas."""
    media_expr = (
        Avaliacao.nota_atendimento + Avaliacao.nota_pontualidade + Avaliacao.nota_explicacao
    ) / 3.0
    sub = (
        db.session.query(
            Avaliacao.medico_id.label("medico_id"),
            func.avg(media_expr).label("media"),
            func.count(Avaliacao.id).label("total"),
        )
        .filter(Avaliacao.status == Avaliacao.APROVADA)
        .group_by(Avaliacao.medico_id)
        .subquery()
    )
    consulta = db.session.query(Medico, sub.c.media, sub.c.total).outerjoin(
        sub, Medico.id == sub.c.medico_id
    )
    if termo:
        like = f"%{termo}%"
        consulta = consulta.filter(or_(Medico.nome.ilike(like), Medico.especialidade.ilike(like)))
    if especialidade:
        consulta = consulta.filter(Medico.especialidade == especialidade)
    if cidade:
        consulta = consulta.filter(Medico.cidade == cidade)
    # Melhor avaliados primeiro; sem avaliação vão para o fim.
    consulta = consulta.order_by(
        sub.c.media.is_(None), sub.c.media.desc(), Medico.nome.asc()
    )
    return [(m, round(media, 2) if media is not None else None, total or 0) for m, media, total in consulta.all()]


def listar_especialidades():
    return [e for (e,) in db.session.query(Medico.especialidade).distinct().order_by(Medico.especialidade)]


def listar_cidades():
    return [c for (c,) in db.session.query(Medico.cidade).distinct().order_by(Medico.cidade)]


# ---------- Avaliações ----------
def buscar_avaliacao(avaliacao_id: int):
    return db.session.get(Avaliacao, avaliacao_id)


def buscar_avaliacao_do_paciente(paciente_id: int, medico_id: int):
    return Avaliacao.query.filter_by(paciente_id=paciente_id, medico_id=medico_id).first()


def listar_avaliacoes_aprovadas(medico_id: int):
    return (
        Avaliacao.query.filter_by(medico_id=medico_id, status=Avaliacao.APROVADA)
        .order_by(Avaliacao.atualizado_em.desc())
        .all()
    )


def listar_avaliacoes_pendentes():
    return Avaliacao.query.filter_by(status=Avaliacao.PENDENTE).order_by(Avaliacao.criado_em).all()
