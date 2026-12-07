# U2 · Modelo de processo de desenvolvimento

## Escolha: incremental ágil com Kanban (iterações curtas, "Scrum-solo")

Fundamentação: Sommerville (2018), cap. 2 (modelos de processo: cascata, incremental, integração e
configuração) e cap. 3 (métodos ágeis: Scrum, XP, Kanban); Pressman e Maxim (2021), parte de processo.

| Critério | Cascata | Incremental ágil + Kanban (escolhido) |
|---|---|---|
| Requisitos estáveis desde o início? | Exige | Não exige — regras como a moderação podem ser refinadas a cada iteração |
| Feedback antecipado | Só no fim | A cada iteração (3 apresentações do Ciclo 2) |
| Tamanho da equipe | Indiferente | Ideal para equipe pequena; cerimônias do Scrum reduzidas |
| Risco de não entregar nada funcionando | Alto | Baixo — cada iteração termina com software executável |
| Documentação | Pesada, antes do código | Suficiente e versionada junto ao código (docs/, ADRs) |

**Por que não Scrum completo:** Scrum pressupõe papéis distintos (PO, Scrum Master, time). Com um
único integrante, mantive os **artefatos** (backlog priorizado, incremento, Definição de Pronto) e os
**eventos essenciais** em versão reduzida (planejamento e retrospectiva por iteração), e usei o
**Kanban** com limite de WIP = 2 para controlar o fluxo — combinação descrita por Sommerville (cap. 3)
como adaptação ágil para equipes pequenas.

**Práticas de XP adotadas:** testes automatizados antes da integração (CI), pequenas entregas,
refatoração contínua, padrões de código.

## Iterações do Ciclo 2

| Iteração | Período | Objetivo | Entrega |
|---|---|---|---|
| 1 · Jornada e planejamento | out/2026 | Problema, BPMN, requisitos, arquitetura, TAP/EAP/cronograma/riscos | US-01, US-02, US-03, US-06 |
| 2 · Construção e qualidade | nov/2026 | Avaliação, moderação, CI | US-04, US-05, US-07, T-01 |
| 3 · Entrega e sustentação | dez/2026 | Release, handover, lições aprendidas | T-02, T-03, tag v1.0.0 |

## Fluxo de trabalho no Git (GitHub Flow)

1. Cada item do backlog vira uma *issue* e um cartão no GitHub Projects.
2. Branch `feature/<item>` a partir de `main`.
3. Commits pequenos com mensagem no padrão *Conventional Commits* (`feat:`, `test:`, `docs:`).
4. Pull request para `main` → CI executa testes e cobertura → mescla somente com CI verde.
5. Release: tag `vX.Y.Z` em `main` + GitHub Release com notas do `CHANGELOG.md`.
