# U6 · Testes e qualidade

Fundamentação: Sommerville (2018), cap. 8 — Teste de software (teste de desenvolvimento em níveis de
unidade, componente e sistema; teste de regressão; desenvolvimento dirigido a testes); Pressman e
Maxim (2021), estratégias e técnicas de teste (caixa-preta: partição de equivalência e análise de
valor-limite).

## 1. Estratégia

| Nível | Arquivo | O que cobre | Técnica |
|---|---|---|---|
| Unidade | `tests/test_servicos.py` | RN-01…RN-09 isoladas da web | Partição de equivalência e **valor-limite** (notas 0/1/5/6; comentário 500/501; CRM 3/4/6/7 dígitos) |
| Integração / sistema | `tests/test_rotas.py` | Fluxos HTTP completos, autorização, health check, seed | Cenários das histórias de usuário (critérios de aceitação) |
| Regressão | Ambos, a cada push | Todo defeito corrigido ganha teste `test_defNN_*` | Pipeline GitHub Actions |
| Exploratório manual | Navegador | Usabilidade e textos | Roteiro: buscar → avaliar → moderar → celular |

Banco **SQLite em memória** por teste (fixture `app` em `tests/conftest.py`): testes independentes e
reprodutíveis.

## 2. Como executar

```powershell
pytest                       # roda tudo com relatório de cobertura (pytest.ini)
pytest --cov-fail-under=85   # mesmo critério do pipeline
```

## 3. Resultado atual

- **72 testes passando**, **cobertura de 99%** das linhas do pacote `app` (medida com pytest-cov).
- Pipeline: `.github/workflows/ci.yml` em Python 3.11, 3.12 e 3.13; falha se a cobertura cair abaixo de 85%.

## 4. Registro de defeitos

Cada defeito abaixo deve ser aberto como **issue** no GitHub com o modelo
`.github/ISSUE_TEMPLATE/defeito.md` e fechado pelo commit/PR da correção (`Fixes #N`).

| ID | Descrição | Como foi encontrado | Severidade | Correção | Teste de regressão | Status |
|---|---|---|---|---|---|---|
| DEF-01 | Testes emitiam `ResourceWarning: unclosed database` (conexão SQLite em memória não liberada) | Saída do pytest | Baixa | `db.engine.dispose()` no teardown da fixture | Suíte sem warnings | Corrigido |
| DEF-02 | Logs com acentos aparecem corrompidos ("M�dico") no console do Windows | Execução do `flask seed` no Windows | Baixa | — (configurar `PYTHONIOENCODING=utf-8` no ambiente) | — | Aberto (documentado no README) |
| DEF-03 | Data da avaliação exibida em UTC: avaliação feita às 21h30 de 06/12 aparecia como 07/12 | Teste exploratório no navegador | Média | Filtro `data_local` converte para UTC−3 | `test_def03_data_exibida_no_horario_de_brasilia` | Corrigido |
| DEF-04 | Texto "3 avaliaçãoões" na busca e no perfil | Teste exploratório no navegador | Baixa | Plural correto no template | `test_def04_plural_de_avaliacoes` | Corrigido |
| DEF-05 | Média divergente: busca mostrava 4.4 e perfil 4.5 para as mesmas avaliações (arredondamento intermediário) | Comparação visual busca × perfil | **Alta** (confiança na nota é o valor do produto) | Média calculada sobre notas brutas nos dois lugares | `test_def05_media_do_perfil_igual_a_da_busca` | Corrigido |
| DEF-06 | Senha padrão do admin (`seed`), senha dos pacientes demo e `SECRET_KEY` padrão publicadas no repositório público: implantação sem configurar variáveis teria credenciais conhecidas (OWASP A07) | Revisão de segurança antes da entrega | **Alta** | Seed gera senhas aleatórias; produção sem `AVALIAMED_SECRET_KEY` não sobe; README sem senhas (ADR-005) | `test_def06_*` (6 testes) | Corrigido |

**Lição:** DEF-06 mostrou que "dados fictícios" não tornam uma senha padrão inofensiva: o risco está na implantação, não nos dados. Além disso, os três defeitos visíveis ao usuário (DEF-03…05) passaram pela suíte automatizada e só
apareceram no teste exploratório — por isso o teste manual ficou na Definição de Pronto (A09).
