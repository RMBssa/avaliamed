# Encerramento: termo de aceite e lições aprendidas

## Termo de aceite — AvaliaMed v1.0.0

| Item | Registro |
|---|---|
| Projeto | AvaliaMed — avaliação da qualidade do atendimento médico |
| Opção / equipe | B · Projeto pessoal · individual — Rafael Muniz Braga |
| Release entregue | v1.0.0 |
| Repositório | <https://github.com/RMBssa/avaliamed> |
| Entregáveis | Aplicação, suíte de testes + CI, docs/ (BPMN, requisitos, arquitetura, UML, protótipo, ADRs), plano A01–A12, release, roteiro de retomada |

| Critério de aceite (A01) | Evidência | Atendido? |
|---|---|---|
| Itens M e S do backlog concluídos | `docs/03-backlog-moscow.md` + quadro Kanban | ☐ |
| Suíte verde no CI, cobertura ≥ 85% | Execução do GitHub Actions na tag v1.0.0 | ☐ |
| Release publicada | GitHub Release v1.0.0 | ☐ |
| Terceiro executa o sistema só com o README | Teste de retomada | ☐ |

Aceite do patrocinador: ______________________________  Data: ____/____/2026
Prof. Uender Amaral

## Lições aprendidas

| Categoria | Lição | Ação para o futuro |
|---|---|---|
| Funcionou | Regras de negócio isoladas na camada de serviços → 100% de cobertura e refatoração segura | Repetir o padrão de camadas (ADR-001) |
| Funcionou | Artefatos gerados por script (BPMN, plano de gestão) ficaram versionados e coerentes | Manter "documentação como código" |
| Não funcionou | Suíte automatizada não detectou DEF-03/04/05 (data, plural, média divergente) | Teste exploratório ao fim de cada história; testes que comparam o mesmo dado em telas diferentes |
| Faria diferente | CSRF deixado para depois virou débito (US-10) | Usar Flask-WTF desde o primeiro formulário |
| Faria diferente | Burndown dependeu de anotação manual | Registrar data real de cada movimentação no Kanban |
| Gestão | Equipe de uma pessoa concentra risco (R-01, R-07) | Escopo MoSCoW rígido e documentação de retomada desde o início |

Fundamentação: Sommerville (2018), cap. 22 — revisões pós-projeto como fonte de melhoria do processo.
