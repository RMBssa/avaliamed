"""Dados iniciais e comando `flask --app app seed`.

Os dados são fictícios (nomes e CRMs inventados) para demonstração.
"""
import os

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
SENHA_DEMO = "paciente123"  # apenas para dados fictícios de demonstração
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


def popular(admin_email: str, admin_senha: str) -> None:
    if not Usuario.query.filter_by(email=admin_email).first():
        admin = Usuario(nome="Administrador", email=admin_email, perfil=Usuario.ADMIN)
        admin.definir_senha(admin_senha)
        db.session.add(admin)
        db.session.commit()
    if Medico.query.count() == 0:
        medicos = [servicos.cadastrar_medico(*dados) for dados in MEDICOS_DEMO]
        pacientes = [
            servicos.cadastrar_paciente(nome, email, SENHA_DEMO)
            for nome, email in PACIENTES_DEMO
        ]
        for i_pac, i_med, notas, comentario in AVALIACOES_DEMO:
            servicos.avaliar_medico(pacientes[i_pac], medicos[i_med].id, *notas, comentario)


def registrar_comandos(app):
    @app.cli.command("seed")
    def seed():
        """Cria o administrador (variáveis AVALIAMED_ADMIN_*) e médicos de demonstração."""
        email = os.environ.get("AVALIAMED_ADMIN_EMAIL", "admin@avaliamed.local")
        senha = os.environ.get("AVALIAMED_ADMIN_SENHA", "admin12345")
        popular(email, senha)
        click.echo(f"Seed concluído. Admin: {email}")
