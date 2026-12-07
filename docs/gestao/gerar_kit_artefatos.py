"""Gera o Plano Simplificado de Gerenciamento (A01–A12) do AvaliaMed.

Fonte única dos dados de gestão -> produz:
  - docs/gestao/Kit_Artefatos_AvaliaMed.xlsx  (planilha com fórmulas e gráfico de burndown)
  - docs/gestao/plano-gerenciamento.md         (mesmo conteúdo legível no GitHub)

Executar a partir da raiz do repositório:  python docs/gestao/gerar_kit_artefatos.py
Referências: SOMMERVILLE (2018) cap. 22 e 23; PMI. Guia PMBOK. 6. ed. 2017 (TAP, EAP, RACI, riscos, valor agregado).
"""
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

PASTA = Path(__file__).parent
GERENTE = "Rafael Muniz Braga"
INICIO = date(2026, 10, 5)  # segunda-feira
PREENCHER = "PREENCHER"

# ------------------------------------------------------------------ dados
TAP = [
    ("Projeto", "AvaliaMed — plataforma web para avaliar a qualidade do atendimento médico"),
    ("Opção", "B · Projeto pessoal · equipe individual"),
    ("Gerente do projeto / equipe", GERENTE + " (gerente, desenvolvedor e testador)"),
    ("Patrocinador / cliente acadêmico", "Prof. Uender Amaral — Engenharia de Software, CEUB 2026/2"),
    ("Justificativa", "Pacientes escolhem médicos sem informação estruturada sobre a qualidade do atendimento; avaliações existentes são genéricas e sem moderação."),
    ("Objetivo", "Entregar, até a defesa final de dez/2026, a release v1.0.0 com busca, avaliação em 3 critérios, moderação, testes automatizados em CI e documentação de retomada."),
    ("Critérios de sucesso", "Itens M e S do backlog concluídos; suíte verde no CI com cobertura >= 85%; release publicada; aceite do professor."),
    ("Escopo macro", "Conta de paciente, busca/ranking, avaliação e moderação, cadastro de médicos, health check, CI, release."),
    ("Fora do escopo", "App mobile nativo, resposta do médico, validação do CRM no CFM, LGPD completa."),
    ("Premissas", "Dedicação média de 10 h/semana; ferramentas gratuitas (GitHub, Actions, VS Code)."),
    ("Restrições", "Prazo do Ciclo 2 (out–dez/2026); um único integrante; custo zero."),
    ("Marcos", "Iteração 1 (fim de out) · Iteração 2 (fim de nov) · Iteração 3 e release (início de dez) · Defesa final (dez)."),
    ("Riscos de alto nível", "Sobrecarga do único integrante; conteúdo ofensivo; diferença SQLite × PostgreSQL."),
]

PARTES = [
    ("Paciente", "Usuário final", "Escolher melhor e registrar experiência", "Alta", "Alto", "Validação do protótipo; feedback"),
    ("Administrador/moderador", "Usuário interno", "Cadastro correto e conteúdo respeitoso", "Alta", "Alto", "Requisitos de moderação"),
    ("Médico avaliado", "Afetado", "Avaliação justa, sem ofensas", "Média", "Médio", "Regras RN-06/RN-08"),
    ("Prof. Uender Amaral", "Patrocinador / avaliador", "Jornada de engenharia evidenciada", "Alta", "Alto", "Apresentações das iterações; aceite"),
    (GERENTE, "Gerente e executor", "Entregar e aprender", "Alta", "Alto", "Todo o projeto"),
]

ESCOPO = [
    ("Entregável", "Critério de aceitação"),
    ("Aplicação web AvaliaMed v1.0.0", "Executa com `python run.py` seguindo o README; health check retorna 200"),
    ("Suíte automatizada + pipeline CI", "Verde no GitHub Actions; cobertura >= 85%"),
    ("Documentação de engenharia (docs/)", "BPMN, requisitos, backlog, arquitetura, dados, UML, protótipo, testes, ADRs"),
    ("Plano de gerenciamento A01–A12", "Esta planilha e docs/gestao/plano-gerenciamento.md atualizados"),
    ("Release e handover", "Tag v1.0.0, GitHub Release, roteiro de retomada, lições aprendidas, termo de aceite"),
]

# EAP / cronograma: (código, nome, duração em dias úteis, predecessoras, iteração)
TAREFAS = [
    ("1.1", "Termo de abertura (TAP)", 2, [], 1),
    ("1.2", "EAP e cronograma", 2, ["1.1"], 1),
    ("1.3", "Riscos, RACI e comunicação", 1, ["1.2"], 1),
    ("2.1", "Problema, visão e atributos de qualidade", 2, ["1.1"], 1),
    ("2.2", "Modelagem do processo (BPMN)", 2, ["2.1"], 1),
    ("2.3", "Requisitos e histórias de usuário", 3, ["2.2"], 1),
    ("2.4", "Backlog priorizado (MoSCoW)", 1, ["2.3", "1.3"], 1),
    ("3.1", "Arquitetura e ADRs", 2, ["2.4"], 1),
    ("3.2", "Modelo de dados", 1, ["3.1"], 1),
    ("3.3", "Diagramas UML", 2, ["3.2"], 1),
    ("3.4", "Protótipo de interface", 2, ["2.4"], 1),
    ("4.1", "Ambiente, repositório e pipeline CI", 2, ["3.1"], 2),
    ("4.2", "Conta e autenticação (US-01, US-02)", 3, ["4.1", "3.2"], 2),
    ("4.3", "Médicos, busca e ranking (US-03, US-06)", 4, ["4.2"], 2),
    ("4.4", "Avaliação em 3 critérios (US-04)", 5, ["4.3"], 2),
    ("4.5", "Moderação (US-07)", 3, ["4.4"], 2),
    ("4.6", "Editar/remover avaliação (US-05)", 2, ["4.4"], 2),
    ("5.1", "Testes de unidade e integração", 4, ["4.4"], 2),
    ("5.2", "Teste exploratório e correção de defeitos", 3, ["4.5", "4.6", "5.1", "3.3", "3.4"], 3),
    ("6.1", "Health check e logs", 1, ["5.2"], 3),
    ("6.2", "Release v1.0.0 (tag + GitHub Release)", 1, ["6.1"], 3),
    ("6.3", "README e roteiro de retomada", 2, ["6.2"], 3),
    ("6.4", "Lições aprendidas e termo de aceite", 1, ["6.3"], 3),
    ("6.5", "Preparação da defesa final", 3, ["6.4"], 3),
]
PACOTES = {"1": "Gerenciamento", "2": "Análise", "3": "Projeto", "4": "Construção", "5": "Qualidade", "6": "Entrega e sustentação"}

RACI_PAPEIS = ["Rafael (gerente/dev/QA)", "Prof. Uender (patrocinador)", "Usuários-teste"]
RACI = [
    ("TAP e escopo", "R/A", "C", "—"),
    ("Requisitos e BPMN", "R/A", "C", "C"),
    ("Arquitetura e ADRs", "R/A", "I", "—"),
    ("Implementação", "R/A", "—", "—"),
    ("Testes automatizados", "R/A", "—", "—"),
    ("Teste exploratório / usabilidade", "R/A", "—", "C"),
    ("Moderação de conteúdo (operação)", "R/A", "—", "—"),
    ("Release e handover", "R/A", "I", "—"),
    ("Apresentações das iterações", "R", "A", "—"),
    ("Aceite final", "R", "A", "—"),
]

# (id, risco, prob 1-3, impacto 1-3, resposta, responsável, indicador/gatilho, status)
RISCOS = [
    ("R-01", "Sobrecarga do único integrante (outras disciplinas, trabalho) atrasa entregas", 3, 3,
     "Mitigar: escopo MoSCoW, WIP=2, itens C/W cortáveis", GERENTE, "SPI < 0,9 ou burndown acima da linha ideal por 2 semanas", "Monitorando"),
    ("R-02", "Comentários ofensivos/difamatórios publicados sobre médicos reais", 2, 3,
     "Mitigar: moderação por termos + revisão humana (ADR-003)", GERENTE, "Nº de pendentes > 10 ou denúncia recebida", "Mitigado"),
    ("R-03", "Comportamento diferente entre SQLite (MVP) e PostgreSQL (produção)", 2, 2,
     "Mitigar: ORM, datas em UTC, rodar suíte contra PostgreSQL antes do deploy", GERENTE, "Falha de teste ao trocar AVALIAMED_DATABASE_URL", "Aberto"),
    ("R-04", "Ausência de proteção CSRF nos formulários", 2, 2,
     "Aceitar no MVP (débito consciente, US-10); implementar antes de publicação aberta", GERENTE, "Publicação em domínio público", "Aceito"),
    ("R-05", "Não conformidade com a LGPD (dados pessoais de pacientes)", 2, 3,
     "Evitar: dados fictícios no MVP; US-13 antes de uso real", GERENTE, "Cadastro de usuários reais", "Aceito"),
    ("R-06", "Perda de código ou ambiente não reprodutível", 1, 3,
     "Mitigar: GitHub como fonte da verdade, CI em máquina limpa, requirements fixos", GERENTE, "CI vermelho em main", "Mitigado"),
    ("R-07", "Conhecimento concentrado em uma pessoa (bus factor = 1)", 3, 2,
     "Mitigar: README, ADRs, roteiro de retomada", GERENTE, "Terceiro não executa o sistema em 15 min só com o README", "Mitigado"),
    ("R-08", "Credenciais ou SECRET_KEY padrão publicadas no repositório público permitem acesso de admin numa implantação", 2, 3,
     "Evitar: seed com senhas aleatórias, produção não sobe sem chave, teste que proíbe segredos no código (ADR-005)", GERENTE,
     "Teste test_def06_codigo_nao_contem_senhas_ou_chaves_padrao vermelho", "Mitigado"),
]

COMUNICACAO = [
    ("Apresentação de iteração", "Professor e turma", "Ao fim de cada iteração", "Presencial (15–20 min)", GERENTE),
    ("Atualização do quadro Kanban", "Professor (consulta)", "A cada mudança de status", "GitHub Projects", GERENTE),
    ("Notas de release", "Professor / usuários", "A cada tag", "GitHub Release + CHANGELOG.md", GERENTE),
    ("Registro de decisões", "Quem assumir o sistema", "A cada decisão estrutural", "docs/adr/", GERENTE),
    ("Registro de defeitos", "Mantenedores", "Ao encontrar defeito", "GitHub Issues (modelo 'Defeito')", GERENTE),
    ("Revisão semanal (retrospectiva solo)", "Próprio integrante", "Semanal (domingo)", "Nota no quadro + ajuste do burndown", GERENTE),
]

QUALIDADE = [
    ("Definição de Pronto (DoD)", "Código em branch + PR; testes novos; suíte verde no CI; cobertura >= 85%; teste exploratório do fluxo afetado; docs/ADR atualizados; cartão movido para Concluído"),
    ("Métrica: cobertura de linhas", "Meta >= 85% (gate no CI). Atual: 99%"),
    ("Métrica: testes passando", "Meta 100%. Atual: 72/72"),
    ("Métrica: defeitos abertos de severidade alta", "Meta 0 na release. Atual: 0 (DEF-05 e DEF-06 corrigidos)"),
    ("Métrica: tempo para retomada", "Meta: terceiro executa o sistema em <= 15 min só com o README"),
    ("Padrões", "PEP 8; Conventional Commits; GitHub Flow (main protegida, PR obrigatório)"),
]

MUDANCAS = [
    ("Fluxo", "1) Registrar pedido como issue com rótulo 'mudança'; 2) analisar impacto pela matriz de rastreabilidade (requisito -> código -> teste); 3) decidir (aceitar na iteração atual, adiar para backlog ou rejeitar); 4) se aceita, atualizar requisitos/backlog e, se estrutural, abrir ADR; 5) implementar via PR com suíte verde."),
    ("Autoridade de decisão", GERENTE + " (escopo técnico); Prof. Uender (mudanças que afetem os critérios de avaliação)"),
]
MUDANCAS_REG = [
    ("MUD-01", "Avaliação com nota única -> três critérios (atendimento, pontualidade, explicação)", "Requisitos RN-04, modelo de dados, UI", "Aceita", "Iteração 1"),
    ("MUD-02", "Incluir moderação de comentários ofensivos", "RN-06/07/08, US-07, ADR-003", "Aceita", "Iteração 2"),
    ("MUD-03", "Resposta do médico às avaliações", "Novo perfil de usuário", "Adiada (W)", "—"),
]

PONTOS_TOTAIS = 36
SEMANAS = 10
# Burndown realizado, registrado ao fim de cada iteração (informado pelo integrante em 07/12/2026).
# semana -> (pontos restantes, marco). Semanas sem medição ficam vazias; o gráfico liga os pontos medidos.
REALIZADO = {
    0: (36, "Início"),
    4: (23, "Fim da Iteração 1 (31/10): US-01, US-02, US-03, US-06 = 13 pts"),
    8: (5, "Fim da Iteração 2 (28/11): US-04, US-05, US-07, T-01 = 18 pts"),
    9: (0, "Fim da Iteração 3 (05/12): T-02, T-03 = 5 pts"),
}
HORAS_REAIS = 72          # horas dedicadas no total, informadas pelo integrante
SEMANA_REFERENCIA = 9     # fim da Iteração 3
REPOSITORIO = "https://github.com/RMBssa/avaliamed"
NA_DEFESA = "Preenchido pelo patrocinador na defesa final"

LICOES = [
    ("O que funcionou", "Escrever as regras de negócio como funções puras na camada de serviços permitiu 100% de cobertura nelas e refatorar sem medo."),
    ("O que funcionou", "Gerar BPMN e plano de gestão a partir de scripts manteve os artefatos versionados e coerentes com o código."),
    ("O que não funcionou", "A suíte automatizada não pegou defeitos de apresentação (DEF-03, DEF-04) nem a divergência de média (DEF-05): faltava comparar telas entre si."),
    ("O que faria diferente", "Teste exploratório guiado ao fim de cada história, não só no fim da construção; testes que comparem o mesmo dado em telas diferentes."),
    ("O que faria diferente", "Usar Flask-WTF desde o início para não acumular o débito de CSRF."),
    ("Para o próximo projeto", "Registrar a data real de cada movimentação no Kanban para que o burndown saia do histórico, não da memória."),
]


# ------------------------------------------------------------------ cálculo do caminho crítico
def dia_util(inicio: date, n: int) -> date:
    """n-ésimo dia útil a partir de `inicio` (n=0 -> o próprio início)."""
    d = inicio
    while d.weekday() >= 5:
        d += timedelta(days=1)
    contados = 0
    while contados < n:
        d += timedelta(days=1)
        if d.weekday() < 5:
            contados += 1
    return d


def cpm():
    por_cod = {t[0]: t for t in TAREFAS}
    es, ef = {}, {}
    for cod, _, dur, pred, _ in TAREFAS:  # já em ordem topológica
        es[cod] = max((ef[p] for p in pred), default=0)
        ef[cod] = es[cod] + dur
    fim = max(ef.values())
    sucessores = {c: [t[0] for t in TAREFAS if c in t[3]] for c in por_cod}
    ls, lf = {}, {}
    for cod, _, dur, _, _ in reversed(TAREFAS):
        lf[cod] = min((ls[s] for s in sucessores[cod]), default=fim)
        ls[cod] = lf[cod] - dur
    linhas = []
    for cod, nome, dur, pred, it in TAREFAS:
        folga = ls[cod] - es[cod]
        linhas.append({
            "cod": cod, "nome": nome, "dur": dur, "pred": ", ".join(pred) or "—", "it": it,
            "es": es[cod], "ef": ef[cod], "ls": ls[cod], "lf": lf[cod], "folga": folga,
            "critica": folga == 0,
            "inicio": dia_util(INICIO, es[cod]), "termino": dia_util(INICIO, ef[cod] - 1),
        })
    return linhas, fim


# ------------------------------------------------------------------ planilha
AZUL = PatternFill("solid", fgColor="1F3864")
CLARO = PatternFill("solid", fgColor="EAF1FB")
AMARELO = PatternFill("solid", fgColor="FFF2CC")
VERMELHO = PatternFill("solid", fgColor="F8D7DA")
FINA = Side(style="thin", color="B4C0D0")
BORDA = Border(left=FINA, right=FINA, top=FINA, bottom=FINA)


def aba(wb, nome, titulo, cabecalho, linhas, larguras):
    ws = wb.create_sheet(nome)
    ws["A1"] = titulo
    ws["A1"].font = Font(bold=True, size=14, color="1F3864")
    ws.append([])
    ws.append(cabecalho)
    for c in ws[3]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = AZUL
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BORDA
    for linha in linhas:
        ws.append(list(linha))
    for row in ws.iter_rows(min_row=4, max_row=ws.max_row):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = BORDA
            if c.value == PREENCHER:
                c.fill = AMARELO
    for i, w in enumerate(larguras, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A4"
    return ws


def gerar_planilha(linhas_cpm, fim):
    wb = Workbook()
    idx = wb.active
    idx.title = "Indice"
    idx["A1"] = "Kit de Artefatos — Plano Simplificado de Gerenciamento · AvaliaMed"
    idx["A1"].font = Font(bold=True, size=14, color="1F3864")
    idx["A2"] = f"Gerente: {GERENTE} · Gerado por docs/gestao/gerar_kit_artefatos.py · Células amarelas: preencher com dados reais"
    itens = [
        ("A01", "Termo de Abertura do Projeto (TAP)"), ("A02", "Registro das partes interessadas"),
        ("A03", "Declaração de escopo"), ("A04", "EAP e dicionário"),
        ("A05", "Cronograma e caminho crítico"), ("A06", "Matriz RACI"),
        ("A07", "Registro de riscos"), ("A08", "Plano de comunicação"),
        ("A09", "Plano de qualidade (DoD e métricas)"), ("A10", "Controle de mudanças"),
        ("A11", "Burndown e valor agregado"), ("A12", "Encerramento: aceite e lições aprendidas"),
    ]
    idx.append([])
    idx.append(["Código", "Artefato"])
    for c in idx[4]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = AZUL
    for item in itens:
        idx.append(item)
    idx.column_dimensions["A"].width = 10
    idx.column_dimensions["B"].width = 50

    aba(wb, "A01_TAP", "A01 · Termo de Abertura do Projeto", ["Campo", "Conteúdo"], TAP, [32, 110])
    aba(wb, "A02_Partes", "A02 · Partes interessadas", ["Parte", "Papel", "Interesse", "Influência", "Impacto", "Envolvimento"], PARTES, [26, 22, 40, 12, 10, 36])
    aba(wb, "A03_Escopo", "A03 · Declaração de escopo", list(ESCOPO[0]), ESCOPO[1:], [42, 90])

    eap = []
    for pac, nome in PACOTES.items():
        eap.append((pac, nome, "", "", ""))
        for t in TAREFAS:
            if t[0].startswith(pac + "."):
                eap.append(("", "", t[0], t[1], f"Iteração {t[4]}"))
    aba(wb, "A04_EAP", "A04 · Estrutura Analítica do Projeto (EAP) — Projeto AvaliaMed",
        ["Pacote", "Nome do pacote", "Código", "Entrega / atividade", "Iteração"], eap, [8, 24, 8, 48, 12])

    ws = aba(
        wb, "A05_Cronograma", f"A05 · Cronograma (dias úteis, início {INICIO:%d/%m/%Y}) — caminho crítico em vermelho",
        ["Código", "Atividade", "Duração (d)", "Predecessoras", "Iteração", "ES", "EF", "LS", "LF", "Folga", "Crítica?", "Início", "Término"],
        [(l["cod"], l["nome"], l["dur"], l["pred"], l["it"], l["es"], l["ef"], l["ls"], l["lf"],
          None, None, l["inicio"], l["termino"]) for l in linhas_cpm],
        [8, 44, 11, 16, 9, 6, 6, 6, 6, 7, 9, 12, 12],
    )
    for r in range(4, ws.max_row + 1):
        ws[f"J{r}"] = f"=H{r}-F{r}"
        ws[f"K{r}"] = f'=IF(J{r}=0,"SIM","não")'
        ws[f"L{r}"].number_format = ws[f"M{r}"].number_format = "DD/MM/YYYY"
    ws.conditional_formatting.add(f"A4:M{ws.max_row}", FormulaRule(formula=[f"$J4=0"], fill=VERMELHO))
    ws.cell(row=ws.max_row + 2, column=1, value=f"Duração total: {fim} dias úteis · término previsto {dia_util(INICIO, fim - 1):%d/%m/%Y}")

    aba(wb, "A06_RACI", "A06 · Matriz RACI (R=executa, A=aprova, C=consultado, I=informado)", ["Atividade", *RACI_PAPEIS], RACI, [36, 24, 26, 18])

    ws = aba(wb, "A07_Riscos", "A07 · Registro de riscos (exposição = probabilidade × impacto)",
             ["ID", "Risco", "Prob. (1-3)", "Impacto (1-3)", "Exposição", "Resposta", "Responsável", "Indicador / gatilho", "Status"],
             [(r[0], r[1], r[2], r[3], None, r[4], r[5], r[6], r[7]) for r in RISCOS],
             [7, 46, 10, 11, 10, 46, 20, 40, 12])
    for r in range(4, ws.max_row + 1):
        ws[f"E{r}"] = f"=C{r}*D{r}"
    ws.conditional_formatting.add(f"E4:E{ws.max_row}", FormulaRule(formula=["$E4>=6"], fill=VERMELHO))

    aba(wb, "A08_Comunicacao", "A08 · Plano de comunicação", ["O quê", "Para quem", "Quando", "Meio", "Responsável"], COMUNICACAO, [34, 24, 26, 34, 22])
    aba(wb, "A09_Qualidade", "A09 · Plano de qualidade", ["Item", "Definição / meta"], QUALIDADE, [36, 100])
    ws = aba(wb, "A10_Mudancas", "A10 · Controle de mudanças", ["Item", "Descrição"], MUDANCAS, [24, 110])
    ws.append([])
    ws.append(["ID", "Mudança", "Impacto", "Decisão", "Quando"])
    for c in ws[ws.max_row]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = AZUL
    for m in MUDANCAS_REG:
        ws.append(m)

    # A11 — burndown (planejado por fórmula; realizado medido ao fim de cada iteração) e valor agregado
    ws = wb.create_sheet("A11_Burndown_EVM")
    ws["A1"] = f"A11 · Burndown ({PONTOS_TOTAIS} pontos, {SEMANAS} semanas) e valor agregado"
    ws["A1"].font = Font(bold=True, size=14, color="1F3864")
    ws["A2"] = ("Realizado: pontos restantes medidos ao fim de cada iteração (quadro Kanban). "
                "Semanas sem medição ficam vazias; o gráfico liga os pontos medidos.")
    ws.append(["Semana", "Data (fim)", "Planejado (ideal)", "Realizado (restante)", "Marco"])
    for c in ws[3]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = AZUL
    for s in range(SEMANAS + 1):
        r = 4 + s
        ws[f"A{r}"] = s
        ws[f"B{r}"] = INICIO + timedelta(days=7 * s - 3 if s else 0)
        ws[f"B{r}"].number_format = "DD/MM/YYYY"
        ws[f"C{r}"] = f"=ROUND({PONTOS_TOTAIS}-{PONTOS_TOTAIS}/{SEMANAS}*A{r},1)"
        if s in REALIZADO:
            ws[f"D{r}"], ws[f"E{r}"] = REALIZADO[s]
    ultima = 4 + SEMANAS
    graf = LineChart()
    graf.display_blanks = "span"
    graf.title = "Burndown — AvaliaMed v1.0"
    graf.y_axis.title = "Pontos restantes"
    graf.x_axis.title = "Semana"
    graf.add_data(Reference(ws, min_col=3, min_row=3, max_col=4, max_row=ultima), titles_from_data=True)
    graf.set_categories(Reference(ws, min_col=1, min_row=4, max_row=ultima))
    graf.height, graf.width = 8, 16
    ws.add_chart(graf, "G3")

    base = ultima + 3
    ws[f"A{base}"] = "Valor agregado (em pontos; 1 ponto ≈ 2 h de esforço)"
    ws[f"A{base}"].font = Font(bold=True)
    evm = [
        ("BAC (orçamento no término, pontos)", PONTOS_TOTAIS),
        ("Semana de referência (fim da Iteração 3)", SEMANA_REFERENCIA),
        ("PV — valor planejado até a semana", f"=ROUND({PONTOS_TOTAIS}/{SEMANAS}*B{base + 2},1)"),
        ("EV — valor agregado (pontos concluídos)", PONTOS_TOTAIS - REALIZADO[SEMANA_REFERENCIA][0]),
        (f"AC — custo real ({HORAS_REAIS} h ÷ 2)", HORAS_REAIS / 2),
        ("SPI = EV/PV (<1 atrasado)", f'=IFERROR(B{base + 4}/B{base + 3},"")'),
        ("CPI = EV/AC (<1 acima do custo)", f'=IFERROR(B{base + 4}/B{base + 5},"")'),
        ("EAC = BAC/CPI", f'=IFERROR(B{base + 1}/B{base + 7},"")'),
    ]
    for i, (rot, val) in enumerate(evm, start=1):
        ws[f"A{base + i}"] = rot
        ws[f"B{base + i}"] = val
        if val == PREENCHER:
            ws[f"B{base + i}"].fill = AMARELO
        if rot.startswith(("SPI", "CPI", "EAC")):
            ws[f"B{base + i}"].number_format = "0.00"
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 14
    ws.column_dimensions["C"].width = 16
    ws.column_dimensions["D"].width = 20
    ws.column_dimensions["E"].width = 58

    ws = aba(wb, "A12_Encerramento", "A12 · Encerramento: aceite e lições aprendidas", ["Tipo", "Registro"], LICOES, [24, 110])
    ws.append([])
    for rot, valor in [("Release entregue", "v1.0.0 — https://github.com/RMBssa/avaliamed/releases/tag/v1.0.0"),
                       ("Repositório", REPOSITORIO),
                       ("Quadro Kanban", "https://github.com/users/RMBssa/projects/1"),
                       ("Data do aceite", NA_DEFESA),
                       ("Aceite do patrocinador (Prof. Uender Amaral)", NA_DEFESA),
                       ("Observações do patrocinador", NA_DEFESA)]:
        ws.append([rot, valor])

    destino = PASTA / "Kit_Artefatos_AvaliaMed.xlsx"
    wb.save(destino)
    return destino


# ------------------------------------------------------------------ markdown
def tabela(cab, linhas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    out += ["| " + " | ".join(str(c) for c in l) + " |" for l in linhas]
    return "\n".join(out)


def gerar_markdown(linhas_cpm, fim):
    criticas = " → ".join(l["cod"] for l in linhas_cpm if l["critica"])
    termino = dia_util(INICIO, fim - 1)
    md = f"""# Plano Simplificado de Gerenciamento (A01–A12) — AvaliaMed

> Gerado por `docs/gestao/gerar_kit_artefatos.py` (mesma fonte da planilha
> [`Kit_Artefatos_AvaliaMed.xlsx`](Kit_Artefatos_AvaliaMed.xlsx)). Não edite à mão: altere o script e rode de novo.
> Fundamentação: Sommerville (2018), cap. 22 (gerenciamento de projetos e riscos) e cap. 23 (planejamento,
> cronograma, estimativas); PMI, *Guia PMBOK*, 6. ed., 2017 (TAP, EAP, RACI, valor agregado).

**Abordagem de gestão:** híbrida — artefatos preditivos leves (TAP, EAP, cronograma com caminho crítico)
para fixar marcos e prazos das apresentações, e execução ágil incremental com Kanban e burndown
(`docs/05-modelo-de-processo.md`). Justificativa: o calendário acadêmico é fixo (marcos preditivos),
mas o escopo detalhado evolui com o feedback de cada iteração (Sommerville, cap. 23: planejamento
ágil baseado em histórias e iterações de tempo fixo).

## A01 · Termo de Abertura (TAP)

{tabela(["Campo", "Conteúdo"], TAP)}

## A02 · Partes interessadas

{tabela(["Parte", "Papel", "Interesse", "Influência", "Impacto", "Envolvimento"], PARTES)}

## A03 · Declaração de escopo

{tabela(list(ESCOPO[0]), ESCOPO[1:])}

Exclusões: ver A01 ("Fora do escopo") e itens *W* em `docs/03-backlog-moscow.md`.

## A04 · EAP

```mermaid
flowchart TD
  P[AvaliaMed v1.0]
"""
    for pac, nome in PACOTES.items():
        md += f"  P --> P{pac}[{pac} {nome}]\n"
        for t in TAREFAS:
            if t[0].startswith(pac + "."):
                md += f'  P{pac} --> T{t[0].replace(".", "_")}["{t[0]} {t[1]}"]\n'
    md += f"""```

## A05 · Cronograma e caminho crítico

Início em {INICIO:%d/%m/%Y}; durações em dias úteis (≈ 2 h/dia de dedicação). Duração total: **{fim} dias úteis**,
término previsto **{termino:%d/%m/%Y}**, deixando folga de projeto até a defesa final.

**Caminho crítico (folga zero):** {criticas}

{tabela(["Código", "Atividade", "Dur.", "Pred.", "It.", "ES", "EF", "LS", "LF", "Folga", "Início", "Término"],
        [(("**" + l["cod"] + "**") if l["critica"] else l["cod"], l["nome"], l["dur"], l["pred"], l["it"], l["es"], l["ef"], l["ls"], l["lf"],
          l["folga"], f'{l["inicio"]:%d/%m}', f'{l["termino"]:%d/%m}') for l in linhas_cpm])}

## A06 · Matriz RACI

Equipe de um integrante: os papéis de gerente, desenvolvedor e testador são exercidos pela mesma
pessoa; o professor atua como patrocinador e aprovador das entregas.

{tabela(["Atividade", *RACI_PAPEIS], RACI)}

## A07 · Registro de riscos

{tabela(["ID", "Risco", "P", "I", "P×I", "Resposta", "Responsável", "Indicador / gatilho", "Status"],
        [(r[0], r[1], r[2], r[3], r[2] * r[3], r[4], r[5], r[6], r[7]) for r in RISCOS])}

## A08 · Plano de comunicação

{tabela(["O quê", "Para quem", "Quando", "Meio", "Responsável"], COMUNICACAO)}

## A09 · Plano de qualidade

{tabela(["Item", "Definição / meta"], QUALIDADE)}

## A10 · Controle de mudanças

{tabela(["Item", "Descrição"], MUDANCAS)}

{tabela(["ID", "Mudança", "Impacto", "Decisão", "Quando"], MUDANCAS_REG)}

## A11 · Burndown e valor agregado

Escopo da v1.0: **{PONTOS_TOTAIS} pontos** (itens M e S de `docs/03-backlog-moscow.md`) em **{SEMANAS} semanas**.
Linha ideal: {PONTOS_TOTAIS / SEMANAS:.1f} pontos/semana. A planilha (aba `A11_Burndown_EVM`) traz o gráfico e as
fórmulas de SPI, CPI e EAC.

**Realizado** (pontos restantes medidos ao fim de cada iteração, no quadro Kanban):

{tabela(["Semana", "Data", "Planejado (ideal)", "Realizado", "Marco"],
        [(s, f"{INICIO + timedelta(days=7 * s - 3 if s else 0):%d/%m}", round(PONTOS_TOTAIS - PONTOS_TOTAIS / SEMANAS * s, 1), v, m)
         for s, (v, m) in sorted(REALIZADO.items())])}

**Valor agregado na semana {SEMANA_REFERENCIA} (fim da Iteração 3):**

{tabela(["Indicador", "Valor", "Leitura"], [
    ("BAC", PONTOS_TOTAIS, "orçamento total em pontos"),
    ("PV", f"{PONTOS_TOTAIS / SEMANAS * SEMANA_REFERENCIA:.1f}", "planejado pela linha ideal até a semana"),
    ("EV", PONTOS_TOTAIS - REALIZADO[SEMANA_REFERENCIA][0], "pontos efetivamente concluídos"),
    ("AC", f"{HORAS_REAIS / 2:.0f}", f"{HORAS_REAIS} h ÷ 2 h por ponto"),
    ("SPI = EV/PV", f"{(PONTOS_TOTAIS - REALIZADO[SEMANA_REFERENCIA][0]) / (PONTOS_TOTAIS / SEMANAS * SEMANA_REFERENCIA):.2f}", "> 1: escopo concluído antes do fim da linha ideal de 10 semanas"),
    ("CPI = EV/AC", f"{(PONTOS_TOTAIS - REALIZADO[SEMANA_REFERENCIA][0]) / (HORAS_REAIS / 2):.2f}", "= 1: esforço dentro do previsto"),
])}

## A12 · Encerramento

{tabela(["Tipo", "Registro"], LICOES)}

Termo de aceite: ver `docs/12-encerramento-aceite-licoes.md`.
"""
    destino = PASTA / "plano-gerenciamento.md"
    destino.write_text(md, encoding="utf-8", newline="\n")
    return destino


if __name__ == "__main__":
    linhas, fim = cpm()
    print("Gerado:", gerar_planilha(linhas, fim))
    print("Gerado:", gerar_markdown(linhas, fim))
    print("Caminho crítico:", " -> ".join(l["cod"] for l in linhas if l["critica"]), f"({fim} dias úteis)")
