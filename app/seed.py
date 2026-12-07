"""Dados iniciais e comando `flask --app app seed`.

Os dados são fictícios (nomes e CRMs inventados) para demonstração.

DEF-06 / ADR-005: nenhuma senha fica no código. Se as variáveis
AVALIAMED_ADMIN_SENHA / AVALIAMED_DEMO_SENHA não forem definidas, o seed gera
senhas aleatórias fortes e as mostra uma única vez no terminal.
"""
import os
import secrets

import click

from . import db
from . import servicos
from .models import Medico, Usuario

MEDICOS_DEMO = [
    ("Dra. Ana Ribeiro", "12345", "DF", "Cardiologia", "Brasília"),
    ("Dr. Bruno Tavares", "23456", "DF", "Dermatologia", "Brasília"),
    ("Dra. Carla Menezes", "34567", "DF", "Pediatria", "Taguatinga"),
    ("Dr. Diego Fontes", "45678", "GO", "Ortopedia", "Goiânia"),
    ("Dra. Elisa Prado", "56789", "DF", "Clínica Médica", "Brasília"),
]
PACIENTES_DEMO = [
    ("Lucas Demo", "lucas@demo.local"),
    ("Beatriz Demo", "beatriz@demo.local"),
    ("Paulo Demo", "paulo@demo.local"),
]
# (índice do paciente, índice do médico, notas, comentário)
AVALIACOES_DEMO = [
    (0, 0, (5, 4, 5), "Explicou o exame com calma e tirou todas as dúvidas."),
    (1, 0, (5, 5, 4), "Pontual e atenciosa."),
    (2, 0, (4, 3, 5), ""),
    (0, 1, (3, 2, 3), "Atendimento rápido demais, atrasou 40 minutos."),
    (1, 2, (5, 5, 5), "Excelente com crianças."),
    (2, 3, (4, 4, 3), "Bom ortopedista."),
    (2, 1, (1, 1, 1), "Que médico incompetente!"),  # cai na moderação (RN-06)
]


def gerar_senha() -> str:
    """Senha aleatória criptograficamente segura (~96 bits de entropia)."""
    return secrets.token_urlsafe(12)


def popular(admin_email: str, admin_senha: str, senha_demo: str) -> dict:
    """Cria admin e dados de demonstração (idempotente).

    Retorna o que foi criado nesta execução: {"admin": bool, "demo": bool}.
    """
    criado = {"admin": False, "demo": False}
    if not Usuario.query.filter_by(email=admin_email).first():
        admin = Usuario(nome="Administrador", email=admin_email, perfil=Usuario.ADMIN)
        admin.definir_senha(admin_senha)
        db.session.add(admin)
        db.session.commit()
        criado["admin"] = True
    if Medico.query.count() == 0:
        medicos = [servicos.cadastrar_medico(*dados) for dados in MEDICOS_DEMO]
        pacientes = [
            servicos.cadastrar_paciente(nome, email, senha_demo) for nome, email in PACIENTES_DEMO
        ]
        for i_pac, i_med, notas, comentario in AVALIACOES_DEMO:
            servicos.avaliar_medico(pacientes[i_pac], medicos[i_med].id, *notas, comentario)
        criado["demo"] = True
    return criado


def registrar_comandos(app):
    @app.cli.command("seed")
    def seed():
        """Cria o administrador e os dados fictícios de demonstração."""
        email = os.environ.get("AVALIAMED_ADMIN_EMAIL", "admin@avaliamed.local")
        senha_admin = os.environ.get("AVALIAMED_ADMIN_SENHA") or gerar_senha()
        senha_demo = os.environ.get("AVALIAMED_DEMO_SENHA") or gerar_senha()
        criado = popular(email, senha_admin, senha_demo)

        click.echo("Seed concluído.")
        if criado["admin"]:
            if os.environ.get("AVALIAMED_ADMIN_SENHA"):
                click.echo(f"  Admin {email}: senha definida por AVALIAMED_ADMIN_SENHA.")
            else:
                click.echo(f"  Admin {email}: senha gerada = {senha_admin}")
        else:
            click.echo(f"  Admin {email} já existia; senha não alterada.")
        if criado["demo"]:
            emails = ", ".join(e for _, e in PACIENTES_DEMO)
            if os.environ.get("AVALIAMED_DEMO_SENHA"):
                click.echo(f"  Pacientes demo ({emails}): senha definida por AVALIAMED_DEMO_SENHA.")
            else:
                click.echo(f"  Pacientes demo ({emails}): senha gerada = {senha_demo}")
        if not (os.environ.get("AVALIAMED_ADMIN_SENHA") and os.environ.get("AVALIAMED_DEMO_SENHA")):
            click.echo("  Anote as senhas geradas: elas não serão mostradas novamente.")
