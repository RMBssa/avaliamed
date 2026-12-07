"""Regras de negócio do AvaliaMed (RN-01 a RN-09, ver docs/02-requisitos.md).

Esta camada não conhece HTTP nem HTML: recebe dados simples, aplica as regras e
lança `RegraNegocioError` quando algo é inválido. Por isso é testada isoladamente.
"""
import logging
import re
import unicodedata

from . import repositorios as repo
from .models import Avaliacao, Medico, Usuario

log = logging.getLogger(__name__)

UFS_VALIDAS = {
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA",
    "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO",
}
TAMANHO_MAX_COMENTARIO = 500
TAMANHO_MIN_SENHA = 8
# RN-06: lista mínima de termos que enviam o comentário para moderação humana.
TERMOS_MODERACAO = {"idiota", "burro", "lixo", "imbecil", "incompetente", "golpista", "ladrao"}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class RegraNegocioError(ValueError):
    """Violação de regra de negócio, com mensagem pronta para o usuário."""


# ---------------------------------------------------------------- usuários
def cadastrar_paciente(nome: str, email: str, senha: str) -> Usuario:
    nome = (nome or "").strip()
    email = (email or "").strip().lower()
    if not nome:
        raise RegraNegocioError("Informe o nome.")
    if not EMAIL_RE.match(email):
        raise RegraNegocioError("E-mail inválido.")
    if len(senha or "") < TAMANHO_MIN_SENHA:
        raise RegraNegocioError(f"A senha deve ter ao menos {TAMANHO_MIN_SENHA} caracteres.")
    # RN-02: e-mail único.
    if repo.buscar_usuario_por_email(email):
        raise RegraNegocioError("Já existe uma conta com este e-mail.")
    usuario = Usuario(nome=nome, email=email, perfil=Usuario.PACIENTE)
    usuario.definir_senha(senha)  # RN-01
    repo.salvar(usuario)
    log.info("Paciente cadastrado id=%s", usuario.id)
    return usuario


def autenticar(email: str, senha: str):
    usuario = repo.buscar_usuario_por_email((email or "").strip().lower())
    if usuario and usuario.verificar_senha(senha or ""):
        return usuario
    log.warning("Falha de login para e-mail informado")
    return None


# ---------------------------------------------------------------- médicos
def cadastrar_medico(nome: str, crm: str, uf: str, especialidade: str, cidade: str) -> Medico:
    nome = (nome or "").strip()
    crm = (crm or "").strip()
    uf = (uf or "").strip().upper()
    especialidade = (especialidade or "").strip()
    cidade = (cidade or "").strip()
    if not all([nome, crm, uf, especialidade, cidade]):
        raise RegraNegocioError("Todos os campos do médico são obrigatórios.")
    # RN-03: CRM com 4 a 6 dígitos e UF válida; par (CRM, UF) único.
    if not re.fullmatch(r"\d{4,6}", crm):
        raise RegraNegocioError("CRM deve conter de 4 a 6 dígitos.")
    if uf not in UFS_VALIDAS:
        raise RegraNegocioError("UF inválida.")
    if repo.buscar_medico_por_crm(crm, uf):
        raise RegraNegocioError(f"Já existe médico com CRM {crm}/{uf}.")
    medico = Medico(nome=nome, crm=crm, uf=uf, especialidade=especialidade, cidade=cidade)
    repo.salvar(medico)
    log.info("Médico cadastrado id=%s crm=%s/%s", medico.id, crm, uf)
    return medico


def resumo_medico(medico_id: int) -> dict:
    """RN-07: média considera apenas avaliações aprovadas."""
    medico = repo.buscar_medico(medico_id)
    if medico is None:
        raise RegraNegocioError("Médico não encontrado.")
    avaliacoes = repo.listar_avaliacoes_aprovadas(medico_id)
    total = len(avaliacoes)

    def media(attr):
        return round(sum(getattr(a, attr) for a in avaliacoes) / total, 2) if total else None

    return {
        "medico": medico,
        "avaliacoes": avaliacoes,
        "total": total,
        # DEF-05: média a partir das notas brutas, sem arredondar cada avaliação antes
        # (mesmo cálculo de repositorios.listar_medicos_com_media).
        "media_geral": round(
            sum(a.nota_atendimento + a.nota_pontualidade + a.nota_explicacao for a in avaliacoes)
            / (3 * total), 2
        ) if total else None,
        "media_atendimento": media("nota_atendimento"),
        "media_pontualidade": media("nota_pontualidade"),
        "media_explicacao": media("nota_explicacao"),
    }


def buscar_medicos(termo: str = "", especialidade: str = "", cidade: str = ""):
    """RN-09: busca por nome/especialidade/cidade, ordenada pela melhor média."""
    return repo.listar_medicos_com_media(
        (termo or "").strip(), (especialidade or "").strip(), (cidade or "").strip()
    )


# ---------------------------------------------------------------- avaliações
def _normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sem_acento.lower()


def precisa_moderacao(comentario: str) -> bool:
    palavras = set(re.findall(r"[a-z]+", _normalizar(comentario or "")))
    return bool(palavras & TERMOS_MODERACAO)


def _validar_nota(valor, rotulo: str) -> int:
    try:
        nota = int(valor)
    except (TypeError, ValueError):
        raise RegraNegocioError(f"Nota de {rotulo} inválida.")
    # RN-04: notas inteiras de 1 a 5.
    if not 1 <= nota <= 5:
        raise RegraNegocioError(f"Nota de {rotulo} deve estar entre 1 e 5.")
    return nota


def avaliar_medico(paciente: Usuario, medico_id: int, atendimento, pontualidade, explicacao,
                   comentario: str = "") -> Avaliacao:
    if paciente is None or paciente.perfil != Usuario.PACIENTE:
        raise RegraNegocioError("Apenas pacientes podem avaliar médicos.")
    medico = repo.buscar_medico(medico_id)
    if medico is None:
        raise RegraNegocioError("Médico não encontrado.")

    notas = (
        _validar_nota(atendimento, "atendimento"),
        _validar_nota(pontualidade, "pontualidade"),
        _validar_nota(explicacao, "explicação"),
    )
    comentario = (comentario or "").strip()
    # RN-06: comentário de até 500 caracteres.
    if len(comentario) > TAMANHO_MAX_COMENTARIO:
        raise RegraNegocioError(
            f"Comentário deve ter no máximo {TAMANHO_MAX_COMENTARIO} caracteres."
        )
    status = Avaliacao.PENDENTE if precisa_moderacao(comentario) else Avaliacao.APROVADA

    # RN-05: uma avaliação por paciente/médico — reavaliar substitui a anterior.
    avaliacao = repo.buscar_avaliacao_do_paciente(paciente.id, medico.id)
    if avaliacao is None:
        avaliacao = Avaliacao(paciente_id=paciente.id, medico_id=medico.id)
    avaliacao.nota_atendimento, avaliacao.nota_pontualidade, avaliacao.nota_explicacao = notas
    avaliacao.comentario = comentario
    avaliacao.status = status
    repo.salvar(avaliacao)
    log.info("Avaliação id=%s medico=%s status=%s", avaliacao.id, medico.id, status)
    return avaliacao


def excluir_minha_avaliacao(paciente: Usuario, medico_id: int) -> None:
    avaliacao = repo.buscar_avaliacao_do_paciente(paciente.id, medico_id)
    if avaliacao is None:
        raise RegraNegocioError("Você ainda não avaliou este médico.")
    repo.excluir(avaliacao)


# ---------------------------------------------------------------- moderação
def moderar(admin: Usuario, avaliacao_id: int, aprovar: bool) -> Avaliacao:
    # RN-08: só administrador modera.
    if admin is None or not admin.is_admin:
        raise RegraNegocioError("Apenas administradores podem moderar avaliações.")
    avaliacao = repo.buscar_avaliacao(avaliacao_id)
    if avaliacao is None:
        raise RegraNegocioError("Avaliação não encontrada.")
    if avaliacao.status != Avaliacao.PENDENTE:
        raise RegraNegocioError("Somente avaliações pendentes podem ser moderadas.")
    avaliacao.status = Avaliacao.APROVADA if aprovar else Avaliacao.REJEITADA
    repo.salvar(avaliacao)
    log.info("Avaliação id=%s moderada -> %s", avaliacao.id, avaliacao.status)
    return avaliacao
