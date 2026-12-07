# ADR-001 · Arquitetura em camadas (rotas → serviços → repositórios → modelo)

**Status:** aceita · **Data:** out/2026 · **Autor:** Rafael Muniz Braga

## Contexto e problema
O valor do AvaliaMed está nas regras de negócio (RN-01…RN-09): uma regra errada (ex.: média
incluindo avaliação ofensiva) destrói a confiança no produto. As regras precisam ser testáveis sem
servidor web, e o banco precisa poder mudar (SQLite no MVP → PostgreSQL em produção).

## Decisão
Separar o código em quatro camadas com dependência em um único sentido:
`app/rotas` (apresentação) → `app/servicos.py` (regras) → `app/repositorios.py` (persistência) → `app/models.py`.
Serviços não importam Flask/HTTP; rotas não contêm SQL nem regras.

## Alternativas analisadas
1. **Tudo nas rotas (Flask "de tutorial")** — mais rápido no início; descartada porque mistura regra,
   HTML e SQL, impedindo testar regras isoladamente.
2. **Arquitetura hexagonal completa (portas e adaptadores com interfaces)** — descartada por excesso
   de cerimônia para um MVP de uma pessoa; camadas já entregam o isolamento necessário.

## Justificativa
SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. Pearson, 2018, **cap. 6 — Projeto de arquitetura**:
o padrão em camadas organiza o sistema em níveis com responsabilidades próprias, permite trocar uma
camada sem reescrever as demais e favorece manutenibilidade e teste.
PRESSMAN; MAXIM (2021), conceitos de projeto: **separação por interesses** e **alta coesão/baixo acoplamento**.

## Consequências positivas
- 100% de cobertura em `servicos.py` com testes que não sobem servidor.
- Mudar o banco = mudar uma variável de ambiente.

## Riscos e consequências negativas
- Mais arquivos para um sistema pequeno; risco de "atalhos" (rota acessando modelo direto).
  Mitigação: revisão no PR (checklist do template).

## Verificação na prática
- `tests/test_servicos.py` roda sem cliente HTTP.
- Busca no código: `grep -r "request" app/servicos.py` não retorna nada.
