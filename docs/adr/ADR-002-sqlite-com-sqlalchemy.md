# ADR-002 · SQLite no MVP, acesso via SQLAlchemy, PostgreSQL em produção

**Status:** aceita · **Data:** out/2026

## Contexto e problema
O MVP deve ser clonado e executado por qualquer pessoa sem instalar servidor de banco
(Ficha 4: "clonar e executar sem apoio oral"), mas uma publicação real precisa de banco concorrente.

## Decisão
Usar **SQLite** em desenvolvimento, testes (em memória) e demonstração; acessar sempre pelo
**SQLAlchemy ORM**; a URL do banco vem de `AVALIAMED_DATABASE_URL` (padrão SQLite). Em produção,
apontar para **PostgreSQL** sem alterar código.

## Alternativas analisadas
1. **PostgreSQL desde o início (via Docker)** — fidelidade maior, mas exige Docker para rodar e testar;
   aumenta a barreira para o avaliador. Descartada para o MVP.
2. **SQL escrito à mão (sqlite3)** — acopla ao dialeto SQLite e perde restrições declarativas. Descartada.

## Justificativa
SOMMERVILLE (2018), **cap. 25 — Gerenciamento de configuração**: separar configuração do código para
que o mesmo artefato rode em ambientes diferentes; **cap. 6**: camada de persistência substituível (ADR-001).

## Consequências positivas
Zero instalação além de Python; testes rápidos e isolados com banco em memória.

## Riscos e consequências negativas
Diferenças de dialeto (ex.: SQLite descarta fuso horário — causa raiz do DEF-03). Mitigação: datas
sempre gravadas em UTC e convertidas na exibição; antes do deploy, rodar a suíte contra PostgreSQL (risco R-03).

## Verificação na prática
`AVALIAMED_DATABASE_URL=postgresql://... pytest` passa (planejado para a publicação).
