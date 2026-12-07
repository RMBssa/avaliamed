# Backlog priorizado (MoSCoW) e quadro Kanban

Priorização MoSCoW conforme Sommerville (2018), cap. 4 (gestão de requisitos) e Unidade 3 da disciplina:
**M** = obrigatório, **S** = importante, **C** = desejável, **W** = fora desta entrega.
Estimativa em *story points* (escala Fibonacci) para alimentar o burndown (A11).

| # | Item | Requisitos | MoSCoW | Pontos | Iteração | Status |
|---|---|---|---|---|---|---|
| US-01 | Criar conta de paciente | RF-01, RN-01, RN-02 | M | 3 | 1 | Concluído |
| US-02 | Entrar e sair | RF-02 | M | 2 | 1 | Concluído |
| US-06 | Cadastrar médico (admin) | RF-06, RN-03 | M | 3 | 1 | Concluído |
| US-03 | Buscar médicos e ranking | RF-03, RN-09 | M | 5 | 1 | Concluído |
| US-04 | Avaliar médico em 3 critérios | RF-04, RN-04, RN-05, RN-06 | M | 8 | 2 | Concluído |
| T-01 | Pipeline CI com cobertura mínima | RNF-01 | M | 3 | 2 | Concluído |
| US-07 | Moderação de avaliações | RF-07, RN-07, RN-08 | S | 5 | 2 | Concluído |
| US-05 | Editar/remover minha avaliação | RF-05 | S | 2 | 2 | Concluído |
| T-02 | Health check e logs | RNF-03 | S | 2 | 3 | Concluído |
| T-03 | Release v1.0.0, README, roteiro de retomada | — | M | 3 | 3 | Concluído |
| US-08 | Paciente denunciar avaliação de terceiro | — | C | 3 | — | Backlog |
| US-09 | Filtro por nota mínima na busca | — | C | 2 | — | Backlog |
| US-10 | Proteção CSRF nos formulários (Flask-WTF) | RNF-02 | C | 2 | — | Backlog (débito consciente) |
| US-11 | Médico responder avaliações | — | W | 5 | — | Fora do escopo |
| US-12 | Validação automática do CRM junto ao CFM | — | W | 8 | — | Fora do escopo |
| US-13 | LGPD completa: consentimento e exclusão de conta | — | W | 5 | — | Fora do escopo |
| US-14 | Aplicativo mobile nativo | — | W | 13 | — | Fora do escopo |

**Total planejado da v1.0 (M + S):** 36 pontos.

## Quadro Kanban

Ferramenta: **GitHub Projects** (quadro do próprio repositório), escolhida no lugar do Trello porque
liga cartões diretamente a issues, pull requests e commits — o critério 6 da rubrica pede "quadro
coerente com o repositório" (equivalência permitida no item "Sobre as ferramentas" do enunciado).

Colunas e política (WIP = 2, por ser equipe de uma pessoa):

| Backlog | A fazer (iteração) | Em andamento (WIP 2) | Em revisão (PR aberto) | Concluído |
|---|---|---|---|---|
| US-08, US-09, US-10 | — | — | — | US-01…US-07, T-01…T-03 |

Regra de movimentação: um cartão só vai para **Concluído** quando o PR foi mesclado em `main` com o
CI verde (Definição de Pronto em `docs/gestao/plano-gerenciamento.md`, A09).
