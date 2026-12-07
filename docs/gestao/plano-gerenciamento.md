# Plano Simplificado de Gerenciamento (A01–A12) — AvaliaMed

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

| Campo | Conteúdo |
|---|---|
| Projeto | AvaliaMed — plataforma web para avaliar a qualidade do atendimento médico |
| Opção | B · Projeto pessoal · equipe individual |
| Gerente do projeto / equipe | Rafael Muniz Braga (gerente, desenvolvedor e testador) |
| Patrocinador / cliente acadêmico | Prof. Uender Amaral — Engenharia de Software, CEUB 2026/2 |
| Justificativa | Pacientes escolhem médicos sem informação estruturada sobre a qualidade do atendimento; avaliações existentes são genéricas e sem moderação. |
| Objetivo | Entregar, até a defesa final de dez/2026, a release v1.0.0 com busca, avaliação em 3 critérios, moderação, testes automatizados em CI e documentação de retomada. |
| Critérios de sucesso | Itens M e S do backlog concluídos; suíte verde no CI com cobertura >= 85%; release publicada; aceite do professor. |
| Escopo macro | Conta de paciente, busca/ranking, avaliação e moderação, cadastro de médicos, health check, CI, release. |
| Fora do escopo | App mobile nativo, resposta do médico, validação do CRM no CFM, LGPD completa. |
| Premissas | Dedicação média de 10 h/semana; ferramentas gratuitas (GitHub, Actions, VS Code). |
| Restrições | Prazo do Ciclo 2 (out–dez/2026); um único integrante; custo zero. |
| Marcos | Iteração 1 (fim de out) · Iteração 2 (fim de nov) · Iteração 3 e release (início de dez) · Defesa final (dez). |
| Riscos de alto nível | Sobrecarga do único integrante; conteúdo ofensivo; diferença SQLite × PostgreSQL. |

## A02 · Partes interessadas

| Parte | Papel | Interesse | Influência | Impacto | Envolvimento |
|---|---|---|---|---|---|
| Paciente | Usuário final | Escolher melhor e registrar experiência | Alta | Alto | Validação do protótipo; feedback |
| Administrador/moderador | Usuário interno | Cadastro correto e conteúdo respeitoso | Alta | Alto | Requisitos de moderação |
| Médico avaliado | Afetado | Avaliação justa, sem ofensas | Média | Médio | Regras RN-06/RN-08 |
| Prof. Uender Amaral | Patrocinador / avaliador | Jornada de engenharia evidenciada | Alta | Alto | Apresentações das iterações; aceite |
| Rafael Muniz Braga | Gerente e executor | Entregar e aprender | Alta | Alto | Todo o projeto |

## A03 · Declaração de escopo

| Entregável | Critério de aceitação |
|---|---|
| Aplicação web AvaliaMed v1.0.0 | Executa com `python run.py` seguindo o README; health check retorna 200 |
| Suíte automatizada + pipeline CI | Verde no GitHub Actions; cobertura >= 85% |
| Documentação de engenharia (docs/) | BPMN, requisitos, backlog, arquitetura, dados, UML, protótipo, testes, ADRs |
| Plano de gerenciamento A01–A12 | Esta planilha e docs/gestao/plano-gerenciamento.md atualizados |
| Release e handover | Tag v1.0.0, GitHub Release, roteiro de retomada, lições aprendidas, termo de aceite |

Exclusões: ver A01 ("Fora do escopo") e itens *W* em `docs/03-backlog-moscow.md`.

## A04 · EAP

```mermaid
flowchart TD
  P[AvaliaMed v1.0]
  P --> P1[1 Gerenciamento]
  P1 --> T1_1["1.1 Termo de abertura (TAP)"]
  P1 --> T1_2["1.2 EAP e cronograma"]
  P1 --> T1_3["1.3 Riscos, RACI e comunicação"]
  P --> P2[2 Análise]
  P2 --> T2_1["2.1 Problema, visão e atributos de qualidade"]
  P2 --> T2_2["2.2 Modelagem do processo (BPMN)"]
  P2 --> T2_3["2.3 Requisitos e histórias de usuário"]
  P2 --> T2_4["2.4 Backlog priorizado (MoSCoW)"]
  P --> P3[3 Projeto]
  P3 --> T3_1["3.1 Arquitetura e ADRs"]
  P3 --> T3_2["3.2 Modelo de dados"]
  P3 --> T3_3["3.3 Diagramas UML"]
  P3 --> T3_4["3.4 Protótipo de interface"]
  P --> P4[4 Construção]
  P4 --> T4_1["4.1 Ambiente, repositório e pipeline CI"]
  P4 --> T4_2["4.2 Conta e autenticação (US-01, US-02)"]
  P4 --> T4_3["4.3 Médicos, busca e ranking (US-03, US-06)"]
  P4 --> T4_4["4.4 Avaliação em 3 critérios (US-04)"]
  P4 --> T4_5["4.5 Moderação (US-07)"]
  P4 --> T4_6["4.6 Editar/remover avaliação (US-05)"]
  P --> P5[5 Qualidade]
  P5 --> T5_1["5.1 Testes de unidade e integração"]
  P5 --> T5_2["5.2 Teste exploratório e correção de defeitos"]
  P --> P6[6 Entrega e sustentação]
  P6 --> T6_1["6.1 Health check e logs"]
  P6 --> T6_2["6.2 Release v1.0.0 (tag + GitHub Release)"]
  P6 --> T6_3["6.3 README e roteiro de retomada"]
  P6 --> T6_4["6.4 Lições aprendidas e termo de aceite"]
  P6 --> T6_5["6.5 Preparação da defesa final"]
```

## A05 · Cronograma e caminho crítico

Início em 05/10/2026; durações em dias úteis (≈ 2 h/dia de dedicação). Duração total: **41 dias úteis**,
término previsto **30/11/2026**, deixando folga de projeto até a defesa final.

**Caminho crítico (folga zero):** 1.1 → 2.1 → 2.2 → 2.3 → 2.4 → 3.1 → 4.1 → 4.2 → 4.3 → 4.4 → 5.1 → 5.2 → 6.1 → 6.2 → 6.3 → 6.4 → 6.5

| Código | Atividade | Dur. | Pred. | It. | ES | EF | LS | LF | Folga | Início | Término |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1.1** | Termo de abertura (TAP) | 2 | — | 1 | 0 | 2 | 0 | 2 | 0 | 05/10 | 06/10 |
| 1.2 | EAP e cronograma | 2 | 1.1 | 1 | 2 | 4 | 6 | 8 | 4 | 07/10 | 08/10 |
| 1.3 | Riscos, RACI e comunicação | 1 | 1.2 | 1 | 4 | 5 | 8 | 9 | 4 | 09/10 | 09/10 |
| **2.1** | Problema, visão e atributos de qualidade | 2 | 1.1 | 1 | 2 | 4 | 2 | 4 | 0 | 07/10 | 08/10 |
| **2.2** | Modelagem do processo (BPMN) | 2 | 2.1 | 1 | 4 | 6 | 4 | 6 | 0 | 09/10 | 12/10 |
| **2.3** | Requisitos e histórias de usuário | 3 | 2.2 | 1 | 6 | 9 | 6 | 9 | 0 | 13/10 | 15/10 |
| **2.4** | Backlog priorizado (MoSCoW) | 1 | 2.3, 1.3 | 1 | 9 | 10 | 9 | 10 | 0 | 16/10 | 16/10 |
| **3.1** | Arquitetura e ADRs | 2 | 2.4 | 1 | 10 | 12 | 10 | 12 | 0 | 19/10 | 20/10 |
| 3.2 | Modelo de dados | 1 | 3.1 | 1 | 12 | 13 | 13 | 14 | 1 | 21/10 | 21/10 |
| 3.3 | Diagramas UML | 2 | 3.2 | 1 | 13 | 15 | 28 | 30 | 15 | 22/10 | 23/10 |
| 3.4 | Protótipo de interface | 2 | 2.4 | 1 | 10 | 12 | 28 | 30 | 18 | 19/10 | 20/10 |
| **4.1** | Ambiente, repositório e pipeline CI | 2 | 3.1 | 2 | 12 | 14 | 12 | 14 | 0 | 21/10 | 22/10 |
| **4.2** | Conta e autenticação (US-01, US-02) | 3 | 4.1, 3.2 | 2 | 14 | 17 | 14 | 17 | 0 | 23/10 | 27/10 |
| **4.3** | Médicos, busca e ranking (US-03, US-06) | 4 | 4.2 | 2 | 17 | 21 | 17 | 21 | 0 | 28/10 | 02/11 |
| **4.4** | Avaliação em 3 critérios (US-04) | 5 | 4.3 | 2 | 21 | 26 | 21 | 26 | 0 | 03/11 | 09/11 |
| 4.5 | Moderação (US-07) | 3 | 4.4 | 2 | 26 | 29 | 27 | 30 | 1 | 10/11 | 12/11 |
| 4.6 | Editar/remover avaliação (US-05) | 2 | 4.4 | 2 | 26 | 28 | 28 | 30 | 2 | 10/11 | 11/11 |
| **5.1** | Testes de unidade e integração | 4 | 4.4 | 2 | 26 | 30 | 26 | 30 | 0 | 10/11 | 13/11 |
| **5.2** | Teste exploratório e correção de defeitos | 3 | 4.5, 4.6, 5.1, 3.3, 3.4 | 3 | 30 | 33 | 30 | 33 | 0 | 16/11 | 18/11 |
| **6.1** | Health check e logs | 1 | 5.2 | 3 | 33 | 34 | 33 | 34 | 0 | 19/11 | 19/11 |
| **6.2** | Release v1.0.0 (tag + GitHub Release) | 1 | 6.1 | 3 | 34 | 35 | 34 | 35 | 0 | 20/11 | 20/11 |
| **6.3** | README e roteiro de retomada | 2 | 6.2 | 3 | 35 | 37 | 35 | 37 | 0 | 23/11 | 24/11 |
| **6.4** | Lições aprendidas e termo de aceite | 1 | 6.3 | 3 | 37 | 38 | 37 | 38 | 0 | 25/11 | 25/11 |
| **6.5** | Preparação da defesa final | 3 | 6.4 | 3 | 38 | 41 | 38 | 41 | 0 | 26/11 | 30/11 |

## A06 · Matriz RACI

Equipe de um integrante: os papéis de gerente, desenvolvedor e testador são exercidos pela mesma
pessoa; o professor atua como patrocinador e aprovador das entregas.

| Atividade | Rafael (gerente/dev/QA) | Prof. Uender (patrocinador) | Usuários-teste |
|---|---|---|---|
| TAP e escopo | R/A | C | — |
| Requisitos e BPMN | R/A | C | C |
| Arquitetura e ADRs | R/A | I | — |
| Implementação | R/A | — | — |
| Testes automatizados | R/A | — | — |
| Teste exploratório / usabilidade | R/A | — | C |
| Moderação de conteúdo (operação) | R/A | — | — |
| Release e handover | R/A | I | — |
| Apresentações das iterações | R | A | — |
| Aceite final | R | A | — |

## A07 · Registro de riscos

| ID | Risco | P | I | P×I | Resposta | Responsável | Indicador / gatilho | Status |
|---|---|---|---|---|---|---|---|---|
| R-01 | Sobrecarga do único integrante (outras disciplinas, trabalho) atrasa entregas | 3 | 3 | 9 | Mitigar: escopo MoSCoW, WIP=2, itens C/W cortáveis | Rafael Muniz Braga | SPI < 0,9 ou burndown acima da linha ideal por 2 semanas | Monitorando |
| R-02 | Comentários ofensivos/difamatórios publicados sobre médicos reais | 2 | 3 | 6 | Mitigar: moderação por termos + revisão humana (ADR-003) | Rafael Muniz Braga | Nº de pendentes > 10 ou denúncia recebida | Mitigado |
| R-03 | Comportamento diferente entre SQLite (MVP) e PostgreSQL (produção) | 2 | 2 | 4 | Mitigar: ORM, datas em UTC, rodar suíte contra PostgreSQL antes do deploy | Rafael Muniz Braga | Falha de teste ao trocar AVALIAMED_DATABASE_URL | Aberto |
| R-04 | Ausência de proteção CSRF nos formulários | 2 | 2 | 4 | Aceitar no MVP (débito consciente, US-10); implementar antes de publicação aberta | Rafael Muniz Braga | Publicação em domínio público | Aceito |
| R-05 | Não conformidade com a LGPD (dados pessoais de pacientes) | 2 | 3 | 6 | Evitar: dados fictícios no MVP; US-13 antes de uso real | Rafael Muniz Braga | Cadastro de usuários reais | Aceito |
| R-06 | Perda de código ou ambiente não reprodutível | 1 | 3 | 3 | Mitigar: GitHub como fonte da verdade, CI em máquina limpa, requirements fixos | Rafael Muniz Braga | CI vermelho em main | Mitigado |
| R-07 | Conhecimento concentrado em uma pessoa (bus factor = 1) | 3 | 2 | 6 | Mitigar: README, ADRs, roteiro de retomada | Rafael Muniz Braga | Terceiro não executa o sistema em 15 min só com o README | Mitigado |
| R-08 | Credenciais ou SECRET_KEY padrão publicadas no repositório público permitem acesso de admin numa implantação | 2 | 3 | 6 | Evitar: seed com senhas aleatórias, produção não sobe sem chave, teste que proíbe segredos no código (ADR-005) | Rafael Muniz Braga | Teste test_def06_codigo_nao_contem_senhas_ou_chaves_padrao vermelho | Mitigado |

## A08 · Plano de comunicação

| O quê | Para quem | Quando | Meio | Responsável |
|---|---|---|---|---|
| Apresentação de iteração | Professor e turma | Ao fim de cada iteração | Presencial (15–20 min) | Rafael Muniz Braga |
| Atualização do quadro Kanban | Professor (consulta) | A cada mudança de status | GitHub Projects | Rafael Muniz Braga |
| Notas de release | Professor / usuários | A cada tag | GitHub Release + CHANGELOG.md | Rafael Muniz Braga |
| Registro de decisões | Quem assumir o sistema | A cada decisão estrutural | docs/adr/ | Rafael Muniz Braga |
| Registro de defeitos | Mantenedores | Ao encontrar defeito | GitHub Issues (modelo 'Defeito') | Rafael Muniz Braga |
| Revisão semanal (retrospectiva solo) | Próprio integrante | Semanal (domingo) | Nota no quadro + ajuste do burndown | Rafael Muniz Braga |

## A09 · Plano de qualidade

| Item | Definição / meta |
|---|---|
| Definição de Pronto (DoD) | Código em branch + PR; testes novos; suíte verde no CI; cobertura >= 85%; teste exploratório do fluxo afetado; docs/ADR atualizados; cartão movido para Concluído |
| Métrica: cobertura de linhas | Meta >= 85% (gate no CI). Atual: 99% |
| Métrica: testes passando | Meta 100%. Atual: 72/72 |
| Métrica: defeitos abertos de severidade alta | Meta 0 na release. Atual: 0 (DEF-05 e DEF-06 corrigidos) |
| Métrica: tempo para retomada | Meta: terceiro executa o sistema em <= 15 min só com o README |
| Padrões | PEP 8; Conventional Commits; GitHub Flow (main protegida, PR obrigatório) |

## A10 · Controle de mudanças

| Item | Descrição |
|---|---|
| Fluxo | 1) Registrar pedido como issue com rótulo 'mudança'; 2) analisar impacto pela matriz de rastreabilidade (requisito -> código -> teste); 3) decidir (aceitar na iteração atual, adiar para backlog ou rejeitar); 4) se aceita, atualizar requisitos/backlog e, se estrutural, abrir ADR; 5) implementar via PR com suíte verde. |
| Autoridade de decisão | Rafael Muniz Braga (escopo técnico); Prof. Uender (mudanças que afetem os critérios de avaliação) |

| ID | Mudança | Impacto | Decisão | Quando |
|---|---|---|---|---|
| MUD-01 | Avaliação com nota única -> três critérios (atendimento, pontualidade, explicação) | Requisitos RN-04, modelo de dados, UI | Aceita | Iteração 1 |
| MUD-02 | Incluir moderação de comentários ofensivos | RN-06/07/08, US-07, ADR-003 | Aceita | Iteração 2 |
| MUD-03 | Resposta do médico às avaliações | Novo perfil de usuário | Adiada (W) | — |

## A11 · Burndown e valor agregado

Escopo da v1.0: **36 pontos** (itens M e S de `docs/03-backlog-moscow.md`) em **10 semanas**.
Linha ideal: 3.6 pontos/semana. A planilha (aba `A11_Burndown_EVM`) traz o gráfico e as
fórmulas de SPI, CPI e EAC.

**Realizado** (pontos restantes medidos ao fim de cada iteração, no quadro Kanban):

| Semana | Data | Planejado (ideal) | Realizado | Marco |
|---|---|---|---|---|
| 0 | 05/10 | 36.0 | 36 | Início |
| 4 | 30/10 | 21.6 | 23 | Fim da Iteração 1 (31/10): US-01, US-02, US-03, US-06 = 13 pts |
| 8 | 27/11 | 7.2 | 5 | Fim da Iteração 2 (28/11): US-04, US-05, US-07, T-01 = 18 pts |
| 9 | 04/12 | 3.6 | 0 | Fim da Iteração 3 (05/12): T-02, T-03 = 5 pts |

**Valor agregado na semana 9 (fim da Iteração 3):**

| Indicador | Valor | Leitura |
|---|---|---|
| BAC | 36 | orçamento total em pontos |
| PV | 32.4 | planejado pela linha ideal até a semana |
| EV | 36 | pontos efetivamente concluídos |
| AC | 36 | 72 h ÷ 2 h por ponto |
| SPI = EV/PV | 1.11 | > 1: escopo concluído antes do fim da linha ideal de 10 semanas |
| CPI = EV/AC | 1.00 | = 1: esforço dentro do previsto |

## A12 · Encerramento

| Tipo | Registro |
|---|---|
| O que funcionou | Escrever as regras de negócio como funções puras na camada de serviços permitiu 100% de cobertura nelas e refatorar sem medo. |
| O que funcionou | Gerar BPMN e plano de gestão a partir de scripts manteve os artefatos versionados e coerentes com o código. |
| O que não funcionou | A suíte automatizada não pegou defeitos de apresentação (DEF-03, DEF-04) nem a divergência de média (DEF-05): faltava comparar telas entre si. |
| O que faria diferente | Teste exploratório guiado ao fim de cada história, não só no fim da construção; testes que comparem o mesmo dado em telas diferentes. |
| O que faria diferente | Usar Flask-WTF desde o início para não acumular o débito de CSRF. |
| Para o próximo projeto | Registrar a data real de cada movimentação no Kanban para que o burndown saia do histórico, não da memória. |

Termo de aceite: ver `docs/12-encerramento-aceite-licoes.md`.
