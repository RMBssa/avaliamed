# ADR-004 · Flask como framework web

**Status:** aceita · **Data:** out/2026

## Contexto e problema
Escolher o framework web Python para um MVP de uma pessoa em ~10 semanas, que precisa deixar a
arquitetura visível para a defesa.

## Decisão
**Flask 3** + Flask-SQLAlchemy + Flask-Login, com *application factory* (`create_app`) e *blueprints*.

## Alternativas analisadas
1. **Django** — "baterias incluídas" (admin, ORM, CSRF). Descartado: impõe sua própria estrutura
   (models/views no mesmo app) e esconde parte das decisões que o trabalho precisa justificar;
   curva maior para o prazo.
2. **FastAPI** — excelente para APIs, mas o MVP é renderizado no servidor (HTML); exigiria front-end separado.

## Justificativa
SOMMERVILLE (2018), cap. 7 — Projeto e implementação: reúso de frameworks e escolha orientada ao
contexto; o micro-framework permite aplicar explicitamente o padrão de camadas (ADR-001).

## Consequências positivas
Código enxuto; `create_app(TestConfig)` facilita testes com banco em memória.

## Riscos e consequências negativas
Recursos que o Django traria prontos precisam ser adicionados: **CSRF ainda não implementado**
(débito consciente US-10, risco R-04).

## Verificação na prática
Aplicação sobe com `python run.py`; suíte de integração cobre todos os blueprints.
