# Caderno de Dinâmicas e Modelos de Entrega — preenchido

| Identificação | Preenchimento |
|---|---|
| Curso | Ciência da Computação · Turma B · 2026/2 |
| Disciplina | Engenharia de Software |
| Projeto integrador | **AvaliaMed** — Opção B · Projeto pessoal (aplica ao AvaliaMed o mesmo caminho seguido com o OS/OFB) |
| Aluno ou equipe | Rafael Muniz Braga (individual) |
| Data | 06 / 12 / 2026 |
| Versão do caderno | v2.0 |

> Toda resposta aponta uma evidência localizável no repositório (arquivo, teste, pipeline ou issue).

---

## Ficha 1 · A jornada completa

| Unidade | Conceito-chave | Evidência no projeto | Ponto a reforçar |
|---|---|---|---|
| U1 · Visão geral | Atributos de qualidade e ética profissional (Sommerville, cap. 1) | `docs/01-visao-e-problema.md` — problema, partes interessadas e **atributos prometidos** (confiança, manutenibilidade, aceitabilidade, eficiência) | Validar o problema com 2–3 usuários reais |
| U2 · Modelos de processo | Incremental ágil + Kanban (Sommerville, cap. 2 e 3) | `docs/05-modelo-de-processo.md` — comparação com cascata e justificativa do "Scrum-solo"; GitHub Flow | Registrar datas reais das iterações no quadro |
| U3 · Requisitos | RF, RN, RNF, histórias com critérios de aceitação, MoSCoW (cap. 4) | `docs/02-requisitos.md`, `docs/03-backlog-moscow.md`, BPMN em `docs/diagramas/processo-avaliacao.bpmn` | — |
| U4 · Projeto do sistema | Arquitetura em camadas, modelagem UML (cap. 5 e 6) | `docs/06-arquitetura.md`, `docs/07-modelo-dados.md`, `docs/08-uml.md`, `docs/09-prototipo.md`, ADR-001…005 | Rodar a suíte contra PostgreSQL (R-03) |
| U5 · Implementação | Projeto e implementação, reúso de framework (cap. 7) | `app/` em camadas; commits por funcionalidade; PRs no GitHub | CSRF pendente (US-10) |
| U6 · Teste do sistema | Teste de desenvolvimento, regressão, valor-limite (cap. 8) | 72 testes, 99% de cobertura, CI em `.github/workflows/ci.yml`; defeitos DEF-01…06 em `docs/10-testes-e-qualidade.md` e como issues #3–#8 no GitHub | Corrigir DEF-02 (issue #4, aberta); teste automatizado de responsividade (RNF-05) |

**Principal evolução técnica no ciclo:** separar regras de negócio da web (camada de serviços), o que permitiu testar todas as regras isoladamente.
**Evidência mais forte hoje:** `pytest` → 72 testes verdes, 99% de cobertura, executados pelo GitHub Actions a cada push.
**Maior lacuna:** segurança para publicação aberta (CSRF, LGPD) e implantação real em PostgreSQL.

*Referência: SOMMERVILLE (2018), cap. 1 a 8; PRESSMAN e MAXIM (2021).*

---

## Ficha 2 · Radar de domínio técnico

> Autoavaliação feita pelo integrante em 06/12/2026.

| Dimensão | 0 | 1 | 2 | 3 | Evidência ou ação de melhoria |
|---|---|---|---|---|---|
| Método e processo | ☐ | ☐ | ☒ | ☐ | Modelo incremental + Kanban aplicado (`docs/05`); ação: consolidar a justificativa com Sommerville cap. 2–3 |
| Requisitos e rastreabilidade | ☐ | ☐ | ☐ | ☒ | Matriz da Ficha 3; testes nomeados pelo requisito (`test_rn05_*`) |
| Projeto e arquitetura | ☐ | ☐ | ☐ | ☒ | ADR-001…005 citando cap. 6 e 7 |
| Implementação e Git | ☐ | ☐ | ☐ | ☒ | GitHub Flow: branches, PRs #1, #2 e #12 mesclados com CI verde (Sommerville cap. 25) |
| Qualidade e testes | ☐ | ☐ | ☐ | ☒ | 99% de cobertura; estratégia justificada com cap. 8 e valor-limite (Pressman) |
| Ambiente e integração contínua | ☐ | ☐ | ☐ | ☒ | CI com matriz Python 3.11–3.13 e gate de cobertura; configuração por variáveis de ambiente (cap. 25) |

**Competência mais consolidada e prova:** qualidade e testes — 72 testes automatizados com 99% de cobertura no CI; 6 defeitos registrados como issues (#3–#8), 5 corrigidos com teste de regressão.
**Competência prioritária:** método e processo — justificar a escolha do modelo incremental ágil + Kanban frente a cascata e Scrum completo.
**Ação concreta, responsável e prazo:** revisar Sommerville cap. 2 e 3, ensaiar a justificativa de `docs/05-modelo-de-processo.md` e responder às perguntas 2 e 8 do banco de arguição sem consulta — Rafael — antes da defesa final.

*Referência: PRESSMAN e MAXIM (2021) — prática profissional.*

---

## Ficha 3 · Matriz de rastreabilidade requisito-teste

| ID | História ou regra | Código relacionado | Teste automatizado | Resultado / evidência |
|---|---|---|---|---|
| RN-01 | Senha nunca em texto puro | `models.py::Usuario.definir_senha` | `test_rn01_senha_nunca_em_texto_puro` | Verde no CI |
| RN-02 | E-mail único | `servicos.cadastrar_paciente` | `test_rn02_email_duplicado_e_rejeitado` | Verde no CI |
| RN-03 | CRM 4–6 dígitos, UF válida, (CRM, UF) único | `servicos.cadastrar_medico`; `UniqueConstraint` | `test_rn03_*` (4 testes) | Verde no CI |
| RN-04 | Notas inteiras 1–5 em 3 critérios | `servicos._validar_nota`; `Avaliacao.nota_geral` | `test_rn04_nota_fora_da_faixa` (0, 6, "x", None, −1), `test_rn04_notas_limite_sao_aceitas` | Verde no CI |
| RN-05 | Uma avaliação por paciente/médico | `servicos.avaliar_medico`; `UniqueConstraint` | `test_rn05_reavaliar_substitui_avaliacao_anterior` | Verde no CI |
| RN-06 | Comentário ≤ 500; ofensivo → pendente | `servicos.precisa_moderacao` | `test_rn06_*` (4 testes), `test_rn06_avaliacao_ofensiva_fica_oculta` | Verde no CI |
| RN-07 | Média só de aprovadas | `servicos.resumo_medico`; `repositorios.listar_medicos_com_media` | `test_rn07_*` (3 testes), `test_def05_*` | Verde no CI |
| RN-08 | Só admin modera, só pendentes | `servicos.moderar`; `rotas/admin.py` | `test_rn08_*` (5 testes), `test_rf07_admin_modera_pela_web` | Verde no CI |
| RN-09 | Ranking pela média | `repositorios.listar_medicos_com_media` | `test_rn09_*` (2 testes) | Verde no CI |
| RNF-02 | Paciente não acessa admin; sem open redirect | `rotas/admin.py::admin_obrigatorio`; `rotas/auth.py::login` | `test_rnf02_*` (2 testes) | Verde no CI |
| RNF-03 | Health check | `rotas/saude.py` | `test_rnf03_health_check` | Verde no CI |

**Requisito crítico ainda sem teste:** RNF-05 (responsividade) — verificado só manualmente (`docs/prototipo/04-celular.jpg`).
**Teste que não aponta requisito identificado:** `test_seed_popula_admin_e_medicos` e `test_comando_cli_seed` — protegem a **reprodutibilidade do ambiente** (Ficha 4), não um RF; documentados como suporte à operação.
**Correção de rastreabilidade e responsável:** criar RNF-06 "o ambiente de demonstração é recriado por um comando" e vinculá-lo aos testes de seed — Rafael.

*Referência: SOMMERVILLE (2018), cap. 4 e cap. 8.*

---

## Ficha 4 · Clínica de sustentação

| Critério | Atende | Parcial | Não atende | Evidência ou lacuna |
|---|---|---|---|---|
| Clonar e executar sem apoio oral | ☒ | ☐ | ☐ | README "Como executar" + `.env.example` + `flask --app app seed` |
| Arquitetura e decisões documentadas | ☒ | ☐ | ☐ | `docs/06-arquitetura.md`, `docs/adr/` |
| Suíte automatizada verde | ☒ | ☐ | ☐ | 72/72, cobertura 99% |
| Pipeline executado a cada push | ☒ | ☐ | ☐ | `.github/workflows/ci.yml` (`on: push`, `pull_request`) |
| Configuração separada do código | ☒ | ☐ | ☐ | `app/config.py` lê `AVALIAMED_*` |
| Release identificável e rastreável | ☒ | ☐ | ☐ | Tag `v1.0.0`, `CHANGELOG.md`, versão no `/health` e no rodapé |
| Log e verificação de saúde | ☐ | ☒ | ☐ | `/health` + logs; falta coleta centralizada/alerta |
| Plano de manutenção e handover | ☒ | ☐ | ☐ | `docs/11-release-e-sustentacao.md` (roteiro de retomada) |

**Risco de sustentação mais crítico:** bus factor = 1 (R-07) — todo o conhecimento em uma pessoa.
**Menor ação capaz de reduzi-lo:** roteiro de retomada + ADRs (feito) e um **teste de retomada** com um colega.
**Como provar a melhoria:** um colega clona o repositório e executa o sistema e a suíte em ≤ 15 min usando só o README; registrar o tempo em issue.

*Referência: SOMMERVILLE (2018), cap. 9 e 25.*

---

## Ficha 5 · Leitura orientada por decisão

- **Autor:** Ian Sommerville
- **Obra:** *Engenharia de software*, 10. ed., São Paulo: Pearson, 2018
- **Capítulo:** 8 — Teste de software (teste de desenvolvimento; teste de regressão; desenvolvimento dirigido a testes)
- **Conceito identificado:** testes de unidade automatizados executados a cada mudança funcionam como **teste de regressão** barato; o teste deve focar nas partes do sistema com regras e decisões.
- **Com minhas palavras:** se cada regra tem um teste que roda sozinho a cada commit, eu descubro na hora quando uma mudança quebra algo que já funcionava — não na apresentação.
- **Decisão do projeto:** concentrar as regras RN-01…RN-09 em `app/servicos.py`, sem dependência de HTTP, cada uma com testes de valor-limite, e bloquear o merge com cobertura < 85% no CI.
- **Alternativa considerada e descarte:** testar apenas pela interface (testes ponta a ponta com navegador) — descartada por ser lenta, frágil e não apontar qual regra falhou.
- **Critério de escolha:** custo de execução (segundos), precisão do diagnóstico (nome do teste = requisito) e viabilidade no CI gratuito.
- **Evidência esperada:** qualquer violação de regra deixa o CI vermelho e aponta o requisito; exemplo real: `test_def05_*` impede que a média volte a divergir.

---

## Ficha 6 · Registro de decisão de arquitetura (ADR)

**Título (ADR-003):** Moderação por lista de termos + revisão humana · **Status:** ☐ proposta ☒ aceita ☐ substituída
(Versão completa: `docs/adr/ADR-003-moderacao-por-lista-de-termos.md`; demais: ADR-001, 002, 004, 005.)

- **Contexto e problema:** avaliações expõem a reputação de pessoas reais; publicar ofensas é inaceitável, mas revisar tudo antes é inviável com um moderador.
- **Decisão:** publicar automaticamente o que não contém termos da lista; comentários com termo ofensivo ficam *pendentes* e fora da média até o admin decidir.
- **Alternativas:** moderação prévia de tudo; classificador de IA externo; nenhuma moderação.
- **Justificativa:** Sommerville (2018), cap. 1 — responsabilidade e ética profissional; cap. 4 — requisitos de proteção derivados de riscos (R-02).
- **Consequências positivas:** regra simples, determinística e 100% testada; não envia dados a terceiros.
- **Riscos/negativas:** falsos negativos (grafias criativas) e manutenção da lista; mitigação futura US-08 (denúncia).
- **Verificação na prática:** `test_rn06_termo_ofensivo_vai_para_moderacao`, `test_rn07_media_considera_apenas_aprovadas`, tela `docs/prototipo/03-moderacao.jpg`.

---

## Ficha 7 · Escopo da evolução no Ciclo 2

| # | Mudança ou evolução | Prioridade | Critério de aceitação | Teste ou evidência |
|---|---|---|---|---|
| 1 | Avaliar médico em 3 critérios (US-04) | ☒ M ☐ S ☐ C ☐ W | Nota fora de 1–5 é rejeitada; reavaliar substitui | `test_rn04_*`, `test_rn05_*` |
| 2 | Moderação de avaliações ofensivas (US-07) | ☐ M ☒ S ☐ C ☐ W | Pendente não entra na média; só admin modera | `test_rn07_*`, `test_rn08_*` |
| 3 | Editar/remover a própria avaliação (US-05) | ☐ M ☒ S ☐ C ☐ W | Após remover, média recalculada | `test_rf05_*` |
| 4 | Denunciar avaliação de terceiro (US-08) | ☐ M ☐ S ☒ C ☐ W | Denúncia envia avaliação para pendente | Backlog (a criar) |
| 5 | Resposta do médico (US-11) | ☐ M ☐ S ☐ C ☒ W | — | Fora desta entrega |

**Recorte da Iteração 1:** conta, login, cadastro de médicos e busca (US-01, 02, 03, 06) + toda a documentação de análise e projeto.
**Fora do escopo:** app mobile, resposta do médico, validação de CRM no CFM, LGPD completa.
**Risco técnico principal:** cálculo de média inconsistente entre telas (materializou-se como DEF-05 e foi corrigido com teste).
**Definição de pronto:** PR com testes novos, CI verde, cobertura ≥ 85%, teste exploratório do fluxo e docs atualizados (A09).

*Referência: SOMMERVILLE (2018), cap. 4 e 9.*

---

## Ficha 8 · Prontidão para release

| Elemento | Definição atual | Responsável | Evidência ou local |
|---|---|---|---|
| Ambiente de publicação | Local (demo) pronto; produção planejada em serviço PaaS gratuito com gunicorn | Rafael | `docs/11-release-e-sustentacao.md` §2 |
| Versão e tag | `v1.0.0` marcada em `main` após suíte verde | Rafael | Tag no repositório; `VERSAO` em `app/config.py` |
| Configurações e segredos | Variáveis `AVALIAMED_*`; `.env` ignorado pelo Git; nenhum segredo padrão no código, produção não sobe sem chave (ADR-005) | Rafael | `.env.example`, `.gitignore` |
| Banco e dados iniciais | SQLite (demo) / PostgreSQL (produção); `flask --app app seed` | Rafael | `app/seed.py`, ADR-002 |
| Pipeline de implantação | CI de testes pronto; deploy manual documentado | Rafael | `.github/workflows/ci.yml` |
| Log e verificação de saúde | Logs de eventos + `GET /health` | Rafael | `app/rotas/saude.py` |
| Rollback e recuperação | Reimplantar tag anterior; backup do banco antes de atualizar | Rafael | `docs/11` §3 |
| Riscos conhecidos | R-03 (SQLite×PostgreSQL), R-04 (CSRF), R-05 (LGPD), DEF-02 | Rafael | A07, `docs/10` |

**Roteiro mínimo:** CI verde → atualizar CHANGELOG → tag `v1.0.0` → GitHub Release → configurar variáveis no servidor → seed → iniciar → checar `/health`.
**Critério de release disponível:** `/health` = 200 com `versao: 1.0.0` e fluxo buscar → avaliar → moderar executado sem erro em ambiente limpo.

*Referência: SOMMERVILLE (2018), cap. 25 e 9.*

---

## Ficha 9 · Acordo de equipe e plano de iterações

| Integrante | Responsabilidade principal | Responsabilidade de apoio | Evidência de contribuição |
|---|---|---|---|
| Rafael Muniz Braga | Todas: gestão, requisitos, arquitetura, código, testes, release | Revisão própria de PR com checklist (DoD) | Autor de todos os commits e PRs; Kanban |

| Marco | Objetivo da apresentação | Entrega mínima | Data pactuada |
|---|---|---|---|
| Iteração 1 | Jornada e planejamento | Problema, BPMN, requisitos, arquitetura, TAP/EAP/cronograma/riscos | 31/10/2026 |
| Iteração 2 | Evolução entregue e testada | Avaliação + moderação com suíte verde no CI | 28/11/2026 |
| Iteração 3 | Sustentação e handover | Release v1.0.0, roteiro de retomada, lições aprendidas | 05/12/2026 |

**Ritual de acompanhamento:** revisão semanal solo (domingo): atualizar Kanban, burndown e riscos (A08).
**Como as decisões são registradas:** ADRs em `docs/adr/` e issues com rótulo `mudança` (A10).
**Como atrasos e riscos são tratados:** se SPI < 0,9 ou burndown acima da linha por 2 semanas (gatilho de R-01), cortar itens *Could* e renegociar o recorte da iteração.

*Referência: SOMMERVILLE (2018), cap. 22 e 23.*

---

## Ficha 10 · Checklist de entrega

- ☒ Jornada reconstruída com evidências localizáveis (Ficha 1).
- ☒ Radar de domínio técnico preenchido com honestidade.
- ☒ Requisitos críticos conectados aos testes (Ficha 3).
- ☒ Lacunas de sustentação identificadas e priorizadas (Ficha 4).
- ☒ Leitura orientada vinculada a decisão real (Ficha 5).
- ☒ ADR com alternativa descartada e justificativa (Ficha 6, `docs/adr/`).
- ☒ Escopo priorizado por MoSCoW e limitado (Ficha 7).
- ☒ Plano de release com responsáveis (Ficha 8).
- ☒ Responsabilidades e marcos pactuados (Ficha 9).
- ☒ Repositório atualizado no GitHub e aplicação executando sem erro.
- ☒ Suíte verde **no pipeline** (GitHub Actions em `main`).
- ☒ Próxima ação, responsável e prazo definidos.

**Próxima ação:** implementar a proteção CSRF (US-10, issue #11) via pull request e publicar a release v1.0.1 com as correções dos PRs #1 e #2. *(Já concluído: Release v1.0.0, issues #3–#11 e quadro Kanban público em <https://github.com/users/RMBssa/projects/1>.)*
**Responsável:** Rafael Muniz Braga · **Prazo:** antes da defesa final · **Link do repositório:** <https://github.com/RMBssa/avaliamed>

---

## Apoio · Banco de perguntas para arguição

| # | Pergunta | Resposta ou evidência |
|---|---|---|
| 1 | Qual requisito este teste protege? | O nome do teste começa pelo ID (`test_rn05_*` → RN-05); matriz na Ficha 3 |
| 2 | Qual decisão de arquitetura é a mais difícil de reverter e por quê? | ADR-001 (camadas): toda a organização do código e dos testes depende dela |
| 3 | Que evidência mostra que a aplicação está operável agora? | `GET /health` → 200 com versão; suíte verde no CI |
| 4 | O que acontece se a implantação falhar no meio? | A versão anterior continua no ar; rollback para a tag anterior + backup do banco (`docs/11` §3) |
| 5 | Qual mudança pode quebrar comportamento já entregue? | Mudar o cálculo da média (já aconteceu: DEF-05) — protegida por `test_def05_*` |
| 6 | Como outra equipe descobre as configurações necessárias? | `.env.example` + tabela no README + `app/config.py` |
| 7 | Que débito técnico foi assumido conscientemente? | CSRF (US-10, R-04) e LGPD (US-13, R-05). Senhas padrão publicadas foram tratadas como defeito (DEF-06), não como débito, e corrigidas (ADR-005) |
| 8 | Qual autor e capítulo sustentam a escolha? | Sommerville cap. 6 (camadas), cap. 8 (testes), cap. 25 (configuração/release); Pressman e Maxim (valor-limite) |
| 9 | Que risco tem maior impacto na próxima iteração? | R-01 (sobrecarga do único integrante), exposição 9 |
| 10 | O que está fora do escopo desta entrega? | Itens *W*: resposta do médico, validação no CFM, LGPD completa, app nativo |
| 11 | Como se comprova que a evolução não introduziu regressão? | CI roda os 72 testes a cada push/PR; merge só com verde |
| 12 | Que documentação permite retomar sem apoio oral? | README + roteiro de retomada (`docs/11` §4) + ADRs |
