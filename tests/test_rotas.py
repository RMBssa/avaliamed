"""Testes de integração (camada web + serviços + banco em memória)."""
from app import servicos
from app.models import Avaliacao, Usuario
from app.seed import MEDICOS_DEMO, popular

from .conftest import login


def test_rnf03_health_check(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok", "banco": "ok", "versao": "1.0.0"}


def test_rf03_pagina_inicial_lista_medicos(client, medico):
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Dra. Ana Ribeiro" in resp.get_data(as_text=True)


def test_rf03_busca_sem_resultado(client, medico):
    resp = client.get("/?q=neurologia")
    assert "Nenhum médico encontrado" in resp.get_data(as_text=True)


def test_rf03_detalhe_do_medico(client, medico):
    resp = client.get(f"/medicos/{medico.id}")
    assert resp.status_code == 200
    assert "ainda não recebeu avaliações" in resp.get_data(as_text=True)


def test_rf03_detalhe_inexistente_retorna_404(client):
    assert client.get("/medicos/999").status_code == 404


def test_rf01_cadastro_pela_web(client, app):
    resp = client.post(
        "/cadastro",
        data={"nome": "Paula", "email": "paula@teste.com", "senha": "senhaForte9"},
        follow_redirects=True,
    )
    assert "Conta criada" in resp.get_data(as_text=True)
    assert Usuario.query.filter_by(email="paula@teste.com").count() == 1


def test_rf01_cadastro_invalido_pela_web(client):
    resp = client.post("/cadastro", data={"nome": "P", "email": "x", "senha": "1"})
    assert resp.status_code == 400


def test_rf02_login_e_logout(client, paciente):
    resp = login(client, "maria@teste.com", "senhaForte1")
    assert "Olá, Maria" in resp.get_data(as_text=True)
    resp = client.get("/logout", follow_redirects=True)
    assert "Você saiu" in resp.get_data(as_text=True)


def test_rf02_login_invalido(client, paciente):
    resp = client.post("/login", data={"email": "maria@teste.com", "senha": "errada"})
    assert resp.status_code == 401


def test_rnf02_login_nao_redireciona_para_site_externo(client, paciente):
    resp = client.post(
        "/login?next=//site-malicioso.com",
        data={"email": "maria@teste.com", "senha": "senhaForte1"},
    )
    assert resp.status_code == 302
    assert "site-malicioso" not in resp.headers["Location"]


def test_rf04_avaliar_exige_login(client, medico):
    resp = client.post(f"/medicos/{medico.id}/avaliar", data={"atendimento": 5})
    assert resp.status_code == 302 and "/login" in resp.headers["Location"]


def test_rf04_avaliar_pela_web(client, paciente, medico):
    login(client, "maria@teste.com", "senhaForte1")
    resp = client.post(
        f"/medicos/{medico.id}/avaliar",
        data={"atendimento": 5, "pontualidade": 4, "explicacao": 5, "comentario": "Excelente!"},
        follow_redirects=True,
    )
    html = resp.get_data(as_text=True)
    assert "foi publicada" in html and "Excelente!" in html


def test_rf04_avaliacao_invalida_mostra_erro(client, paciente, medico):
    login(client, "maria@teste.com", "senhaForte1")
    resp = client.post(
        f"/medicos/{medico.id}/avaliar",
        data={"atendimento": 9, "pontualidade": 4, "explicacao": 5},
        follow_redirects=True,
    )
    assert "entre 1 e 5" in resp.get_data(as_text=True)


def test_rn06_avaliacao_ofensiva_fica_oculta(client, paciente, medico):
    login(client, "maria@teste.com", "senhaForte1")
    resp = client.post(
        f"/medicos/{medico.id}/avaliar",
        data={"atendimento": 1, "pontualidade": 1, "explicacao": 1, "comentario": "golpista"},
        follow_redirects=True,
    )
    html = resp.get_data(as_text=True)
    assert "moderação" in html
    assert "ainda não recebeu avaliações" in html


def test_rf05_excluir_avaliacao_pela_web(client, paciente, medico):
    servicos.avaliar_medico(paciente, medico.id, 3, 3, 3)
    login(client, "maria@teste.com", "senhaForte1")
    resp = client.post(f"/medicos/{medico.id}/avaliacao/excluir", follow_redirects=True)
    assert "foi removida" in resp.get_data(as_text=True)
    resp = client.post(f"/medicos/{medico.id}/avaliacao/excluir", follow_redirects=True)
    assert "ainda não avaliou" in resp.get_data(as_text=True)


def test_rnf02_paciente_nao_acessa_admin(client, paciente):
    login(client, "maria@teste.com", "senhaForte1")
    assert client.get("/admin/medicos").status_code == 403
    assert client.get("/admin/moderacao").status_code == 403


def test_rf06_admin_cadastra_medico(client, admin):
    login(client, "admin@teste.com", "adminSenha1")
    resp = client.post(
        "/admin/medicos",
        data={"nome": "Dr. Novo", "crm": "77777", "uf": "SP", "especialidade": "Neurologia", "cidade": "São Paulo"},
        follow_redirects=True,
    )
    assert "Dr. Novo cadastrado" in resp.get_data(as_text=True)


def test_rf06_admin_cadastro_invalido(client, admin):
    login(client, "admin@teste.com", "adminSenha1")
    resp = client.post(
        "/admin/medicos",
        data={"nome": "Dr. X", "crm": "1", "uf": "SP", "especialidade": "N", "cidade": "SP"},
    )
    assert "CRM deve conter" in resp.get_data(as_text=True)


def test_rf07_admin_modera_pela_web(client, admin, paciente, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 1, 1, 1, "imbecil")
    login(client, "admin@teste.com", "adminSenha1")
    assert "imbecil" in client.get("/admin/moderacao").get_data(as_text=True)
    resp = client.post(f"/admin/moderacao/{av.id}", data={"decisao": "rejeitar"}, follow_redirects=True)
    assert "rejeitada" in resp.get_data(as_text=True)
    assert av.status == Avaliacao.REJEITADA
    resp = client.post(f"/admin/moderacao/{av.id}", data={"decisao": "aprovar"}, follow_redirects=True)
    assert "Somente avaliações pendentes" in resp.get_data(as_text=True)


def test_seed_popula_admin_e_medicos(app):
    popular("adm@seed.com", "senhaSeed1")
    popular("adm@seed.com", "senhaSeed1")  # idempotente
    assert Usuario.query.filter_by(perfil=Usuario.ADMIN).count() == 1
    assert len(servicos.buscar_medicos()) == len(MEDICOS_DEMO)


def test_comando_cli_seed(app):
    resultado = app.test_cli_runner().invoke(args=["seed"])
    assert "Seed concluído" in resultado.output


def test_def03_data_exibida_no_horario_de_brasilia():
    """DEF-03: avaliação feita às 01:30 UTC do dia 07 aparece como dia 06 em Brasília."""
    from datetime import datetime, timezone

    from app import data_local

    assert data_local(datetime(2026, 12, 7, 1, 30)) == "06/12/2026"
    assert data_local(datetime(2026, 12, 7, 1, 30, tzinfo=timezone.utc)) == "06/12/2026"
    assert data_local(datetime(2026, 12, 7, 15, 0)) == "07/12/2026"
    assert data_local(None) == ""


def test_def04_plural_de_avaliacoes(client, paciente, outro_paciente, medico):
    """DEF-04: exibia "2 avaliaçãoões"."""
    servicos.avaliar_medico(paciente, medico.id, 5, 5, 5)
    servicos.avaliar_medico(outro_paciente, medico.id, 4, 4, 4)
    html = client.get("/").get_data(as_text=True)
    assert "2 avaliações" in html and "avaliaçãoões" not in html
    assert "2 avaliações" in client.get(f"/medicos/{medico.id}").get_data(as_text=True)


def test_rnf04_aviso_de_dados_ficticios_no_rodape(client):
    """Ética/LGPD (R-02, R-05): todas as páginas avisam que os dados são fictícios."""
    for url in ["/", "/login", "/cadastro"]:
        assert "Dados de demonstração fictícios" in client.get(url).get_data(as_text=True)
