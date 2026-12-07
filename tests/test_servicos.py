"""Testes de unidade das regras de negócio.

Cada teste cita o requisito que protege (matriz em docs/fichas/caderno-de-dinamicas-preenchido.md, Ficha 3).
"""
import pytest

from app import servicos
from app.models import Avaliacao
from app.servicos import RegraNegocioError


# ---------------- RF-01 / RN-01 / RN-02 — cadastro de paciente
def test_rn01_senha_nunca_em_texto_puro(paciente):
    assert paciente.senha_hash != "senhaForte1"
    assert "senhaForte1" not in paciente.senha_hash
    assert paciente.verificar_senha("senhaForte1")


def test_rn02_email_duplicado_e_rejeitado(paciente):
    with pytest.raises(RegraNegocioError, match="Já existe"):
        servicos.cadastrar_paciente("Outra", "MARIA@teste.com", "outraSenha1")


@pytest.mark.parametrize(
    "nome,email,senha,mensagem",
    [
        ("", "a@b.com", "12345678", "nome"),
        ("Ana", "email-invalido", "12345678", "E-mail"),
        ("Ana", "a@b.com", "curta", "senha"),
    ],
)
def test_rf01_cadastro_com_dados_invalidos(app, nome, email, senha, mensagem):
    with pytest.raises(RegraNegocioError, match=mensagem):
        servicos.cadastrar_paciente(nome, email, senha)


# ---------------- RF-02 — autenticação
def test_rf02_autenticar_com_credenciais_corretas(paciente):
    assert servicos.autenticar("maria@teste.com", "senhaForte1") == paciente


def test_rf02_autenticar_com_senha_errada(paciente):
    assert servicos.autenticar("maria@teste.com", "errada") is None


# ---------------- RF-06 / RN-03 — cadastro de médico
def test_rn03_crm_duplicado_na_mesma_uf(medico):
    with pytest.raises(RegraNegocioError, match="Já existe médico"):
        servicos.cadastrar_medico("Outro", "12345", "DF", "Pediatria", "Brasília")


def test_rn03_mesmo_crm_em_outra_uf_e_permitido(medico):
    outro = servicos.cadastrar_medico("Outro", "12345", "GO", "Pediatria", "Goiânia")
    assert outro.id != medico.id


@pytest.mark.parametrize("crm,uf", [("12", "DF"), ("12a45", "DF"), ("1234567", "DF"), ("12345", "XX")])
def test_rn03_formato_crm_e_uf(app, crm, uf):
    with pytest.raises(RegraNegocioError):
        servicos.cadastrar_medico("Dr. X", crm, uf, "Clínica", "Brasília")


def test_rf06_campos_obrigatorios_do_medico(app):
    with pytest.raises(RegraNegocioError, match="obrigatórios"):
        servicos.cadastrar_medico("", "12345", "DF", "Clínica", "Brasília")


# ---------------- RF-04 / RN-04 — avaliação e notas
def test_rf04_paciente_avalia_medico(paciente, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 5, 4, 3, "Muito atencioso.")
    assert av.status == Avaliacao.APROVADA
    assert av.nota_geral == 4.0


@pytest.mark.parametrize("nota", [0, 6, "x", None, -1])
def test_rn04_nota_fora_da_faixa(paciente, medico, nota):
    with pytest.raises(RegraNegocioError):
        servicos.avaliar_medico(paciente, medico.id, nota, 3, 3)


def test_rn04_notas_limite_sao_aceitas(paciente, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 1, 5, "5")
    assert (av.nota_atendimento, av.nota_pontualidade, av.nota_explicacao) == (1, 5, 5)


def test_rf04_medico_inexistente(paciente):
    with pytest.raises(RegraNegocioError, match="não encontrado"):
        servicos.avaliar_medico(paciente, 999, 5, 5, 5)


def test_rf04_admin_nao_pode_avaliar(admin, medico):
    with pytest.raises(RegraNegocioError, match="Apenas pacientes"):
        servicos.avaliar_medico(admin, medico.id, 5, 5, 5)


# ---------------- RN-05 — uma avaliação por paciente/médico
def test_rn05_reavaliar_substitui_avaliacao_anterior(paciente, medico):
    primeira = servicos.avaliar_medico(paciente, medico.id, 2, 2, 2)
    segunda = servicos.avaliar_medico(paciente, medico.id, 5, 5, 5, "Mudei de opinião")
    assert primeira.id == segunda.id
    assert medico.avaliacoes.count() == 1
    assert segunda.nota_geral == 5.0


def test_rf05_excluir_minha_avaliacao(paciente, medico):
    servicos.avaliar_medico(paciente, medico.id, 4, 4, 4)
    servicos.excluir_minha_avaliacao(paciente, medico.id)
    assert medico.avaliacoes.count() == 0
    with pytest.raises(RegraNegocioError):
        servicos.excluir_minha_avaliacao(paciente, medico.id)


# ---------------- RN-06 — comentário e moderação
def test_rn06_comentario_acima_do_limite(paciente, medico):
    with pytest.raises(RegraNegocioError, match="500"):
        servicos.avaliar_medico(paciente, medico.id, 5, 5, 5, "a" * 501)


def test_rn06_comentario_no_limite_e_aceito(paciente, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 5, 5, 5, "a" * 500)
    assert len(av.comentario) == 500


@pytest.mark.parametrize("texto", ["Médico INCOMPETENTE", "um ladrão!", "que lixo de consulta"])
def test_rn06_termo_ofensivo_vai_para_moderacao(paciente, medico, texto):
    av = servicos.avaliar_medico(paciente, medico.id, 1, 1, 1, texto)
    assert av.status == Avaliacao.PENDENTE


def test_rn06_palavra_contida_nao_dispara_moderacao():
    # "lixeira" contém "lixo" como prefixo, mas não é o termo.
    assert servicos.precisa_moderacao("Deixei o papel na lixeira") is False


# ---------------- RF-03 / RN-07 — média do médico
def test_rn07_media_considera_apenas_aprovadas(paciente, outro_paciente, medico):
    servicos.avaliar_medico(paciente, medico.id, 5, 5, 5)
    servicos.avaliar_medico(outro_paciente, medico.id, 1, 1, 1, "idiota")  # pendente
    resumo = servicos.resumo_medico(medico.id)
    assert resumo["total"] == 1
    assert resumo["media_geral"] == 5.0


def test_rn07_media_por_criterio(paciente, outro_paciente, medico):
    servicos.avaliar_medico(paciente, medico.id, 5, 3, 4)
    servicos.avaliar_medico(outro_paciente, medico.id, 3, 5, 4)
    resumo = servicos.resumo_medico(medico.id)
    assert resumo["media_atendimento"] == 4.0
    assert resumo["media_pontualidade"] == 4.0
    assert resumo["media_explicacao"] == 4.0
    assert resumo["media_geral"] == 4.0


def test_rn07_medico_sem_avaliacoes(medico):
    resumo = servicos.resumo_medico(medico.id)
    assert resumo["total"] == 0 and resumo["media_geral"] is None


def test_rf03_resumo_de_medico_inexistente(app):
    with pytest.raises(RegraNegocioError):
        servicos.resumo_medico(42)


# ---------------- RN-08 — moderação somente por admin
def test_rn08_admin_aprova_pendente(paciente, admin, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 1, 1, 1, "burro")
    servicos.moderar(admin, av.id, aprovar=True)
    assert av.status == Avaliacao.APROVADA
    assert servicos.resumo_medico(medico.id)["total"] == 1


def test_rn08_admin_rejeita_pendente(paciente, admin, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 1, 1, 1, "burro")
    servicos.moderar(admin, av.id, aprovar=False)
    assert av.status == Avaliacao.REJEITADA


def test_rn08_paciente_nao_modera(paciente, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 1, 1, 1, "burro")
    with pytest.raises(RegraNegocioError, match="administradores"):
        servicos.moderar(paciente, av.id, aprovar=True)


def test_rn08_nao_modera_avaliacao_ja_aprovada(paciente, admin, medico):
    av = servicos.avaliar_medico(paciente, medico.id, 5, 5, 5)
    with pytest.raises(RegraNegocioError, match="pendentes"):
        servicos.moderar(admin, av.id, aprovar=False)


def test_rn08_avaliacao_inexistente(admin):
    with pytest.raises(RegraNegocioError, match="não encontrada"):
        servicos.moderar(admin, 999, aprovar=True)


# ---------------- RF-03 / RN-09 — busca e ranking
def test_rn09_busca_ordena_pela_melhor_media(paciente, medico):
    outro = servicos.cadastrar_medico("Dr. Bruno", "99999", "DF", "Cardiologia", "Brasília")
    sem_nota = servicos.cadastrar_medico("Dr. Caio", "88888", "DF", "Cardiologia", "Brasília")
    servicos.avaliar_medico(paciente, medico.id, 3, 3, 3)
    servicos.avaliar_medico(paciente, outro.id, 5, 5, 5)
    nomes = [m.nome for m, _, _ in servicos.buscar_medicos(especialidade="Cardiologia")]
    assert nomes == ["Dr. Bruno", "Dra. Ana Ribeiro", sem_nota.nome]


def test_rn09_busca_por_termo_e_cidade(medico):
    servicos.cadastrar_medico("Dr. Diego", "45678", "GO", "Ortopedia", "Goiânia")
    assert [m.nome for m, _, _ in servicos.buscar_medicos(termo="orto")] == ["Dr. Diego"]
    assert [m.nome for m, _, _ in servicos.buscar_medicos(cidade="Brasília")] == ["Dra. Ana Ribeiro"]


def test_def05_media_do_perfil_igual_a_da_busca(paciente, outro_paciente, medico):
    """DEF-05: perfil mostrava 4.5 e a busca 4.4 para as mesmas avaliações."""
    terceiro = servicos.cadastrar_paciente("Terceiro", "t@teste.com", "senhaForte3")
    servicos.avaliar_medico(paciente, medico.id, 5, 4, 5)
    servicos.avaliar_medico(outro_paciente, medico.id, 5, 5, 4)
    servicos.avaliar_medico(terceiro, medico.id, 4, 3, 5)
    media_busca = servicos.buscar_medicos()[0][1]
    media_perfil = servicos.resumo_medico(medico.id)["media_geral"]
    assert media_busca == media_perfil == 4.44
