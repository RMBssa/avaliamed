# AvaliaMed

[![CI](https://github.com/RMBssa/avaliamed/actions/workflows/ci.yml/badge.svg)](https://github.com/RMBssa/avaliamed/actions/workflows/ci.yml)

Plataforma web onde pacientes **buscam médicos** e **avaliam a qualidade do atendimento** em três
critérios — atendimento, pontualidade e clareza da explicação — com uma avaliação por paciente,
moderação de comentários ofensivos e ranking pela média.

Projeto Integrador · Engenharia de Software · Ciência da Computação · CEUB 2026/2
**Opção B · Projeto pessoal · Equipe individual:** Rafael Muniz Braga

## Como executar (≤ 15 min, Windows/Linux/macOS)

Pré-requisitos: **Python 3.11+** e **Git**.

```powershell
git clone https://github.com/RMBssa/avaliamed.git
cd avaliamed
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
flask --app app seed                  # cria admin e dados fictícios de demonstração
python run.py                         # abre em http://localhost:5000
```

Contas de demonstração criadas pelo `seed` (dados fictícios):

| Perfil | E-mail |
|---|---|
| Administrador | `admin@avaliamed.local` |
| Paciente | `lucas@demo.local`, `beatriz@demo.local`, `paulo@demo.local` |

**As senhas não ficam no repositório.** O `seed` gera senhas aleatórias e as mostra **uma única vez**
no terminal — anote-as. Para escolher as suas, defina antes `AVALIAMED_ADMIN_SENHA` e
`AVALIAMED_DEMO_SENHA` (veja abaixo). Para recomeçar do zero, apague `instance/avaliamed.db` e rode o
`seed` de novo.

Verificação de saúde: <http://localhost:5000/health>

### Configuração (variáveis de ambiente)

Veja [`.env.example`](.env.example). Nenhum segredo fica no código (ADR-005).

| Variável | Padrão | Uso |
|---|---|---|
| `AVALIAMED_ENV` | `desenvolvimento` | Com `producao`, a aplicação **não sobe** sem `AVALIAMED_SECRET_KEY` |
| `AVALIAMED_SECRET_KEY` | aleatória a cada execução (só em desenvolvimento) | Assina o cookie de sessão — **obrigatória em produção** |
| `AVALIAMED_DATABASE_URL` | `sqlite:///avaliamed.db` (em `instance/`) | URL SQLAlchemy (PostgreSQL em produção) |
| `AVALIAMED_LOG_LEVEL` | `INFO` | Nível de log |
| `AVALIAMED_ADMIN_EMAIL` | `admin@avaliamed.local` | E-mail do admin criado pelo `seed` |
| `AVALIAMED_ADMIN_SENHA` / `AVALIAMED_DEMO_SENHA` | geradas aleatoriamente | Senhas do admin e dos pacientes demo criados pelo `seed` |

Exemplo (PowerShell) para uma chave de produção:

```powershell
$env:AVALIAMED_ENV="producao"; $env:AVALIAMED_SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
```

> Windows: se os acentos aparecerem corrompidos no console (DEF-02), rode `$env:PYTHONIOENCODING="utf-8"`.

## Testes

```powershell
pytest            # 72 testes + relatório de cobertura (atual: 99%)
```

O pipeline [`.github/workflows/ci.yml`](.github/workflows/ci.yml) roda a suíte a cada push e PR em
Python 3.11–3.13 e falha se a cobertura cair abaixo de 85%.

## Estrutura

```
app/
  rotas/          apresentação (blueprints Flask)
  templates/      telas (protótipo funcional)
  servicos.py     regras de negócio RN-01…RN-09
  repositorios.py persistência
  models.py       entidades
  config.py       configuração por variáveis de ambiente
tests/            unidade (servicos) e integração (rotas)
docs/             jornada completa — ver índice abaixo
```

## Documentação (jornada do problema ao sistema)

| Etapa | Documento |
|---|---|
| U1 · Problema e visão | [docs/01-visao-e-problema.md](docs/01-visao-e-problema.md) |
| U3 · Requisitos e histórias | [docs/02-requisitos.md](docs/02-requisitos.md) |
| Backlog MoSCoW e Kanban | [docs/03-backlog-moscow.md](docs/03-backlog-moscow.md) |
| Processo de negócio (BPMN) | [docs/04-processo-bpmn.md](docs/04-processo-bpmn.md) · [arquivo .bpmn](docs/diagramas/processo-avaliacao.bpmn) |
| U2 · Modelo de processo | [docs/05-modelo-de-processo.md](docs/05-modelo-de-processo.md) |
| U4 · Arquitetura | [docs/06-arquitetura.md](docs/06-arquitetura.md) |
| Modelo de dados | [docs/07-modelo-dados.md](docs/07-modelo-dados.md) |
| UML | [docs/08-uml.md](docs/08-uml.md) |
| Protótipo | [docs/09-prototipo.md](docs/09-prototipo.md) |
| U6 · Testes e defeitos | [docs/10-testes-e-qualidade.md](docs/10-testes-e-qualidade.md) |
| Release e roteiro de retomada | [docs/11-release-e-sustentacao.md](docs/11-release-e-sustentacao.md) |
| Aceite e lições aprendidas | [docs/12-encerramento-aceite-licoes.md](docs/12-encerramento-aceite-licoes.md) |
| Decisões de arquitetura | [docs/adr/](docs/adr/) |
| Plano de gestão A01–A12 | [docs/gestao/plano-gerenciamento.md](docs/gestao/plano-gerenciamento.md) · [planilha](docs/gestao/Kit_Artefatos_AvaliaMed.xlsx) |
| Caderno de Dinâmicas (Fichas 1–10) | [docs/fichas/caderno-de-dinamicas-preenchido.md](docs/fichas/caderno-de-dinamicas-preenchido.md) |

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson, 2018.
- PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*. 9. ed. Porto Alegre: AMGH, 2021.
- PROJECT MANAGEMENT INSTITUTE. *Guia PMBOK*. 6. ed. Newtown Square: PMI, 2017.
