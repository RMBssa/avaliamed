# U4 · Arquitetura do sistema

Fundamentação: Sommerville (2018), cap. 6 — Projeto de arquitetura (padrão em camadas e MVC);
cap. 7 — Projeto e implementação. Decisões registradas em [`adr/`](adr/).

## 1. Estilo: arquitetura em camadas (ADR-001)

```mermaid
flowchart TB
  U[Navegador do paciente / admin] -->|HTTP| R
  subgraph AvaliaMed [Aplicação Flask]
    R["Apresentação<br/>app/rotas/*.py + app/templates/*.html"]
    S["Regras de negócio<br/>app/servicos.py (RN-01…RN-09)"]
    P["Persistência<br/>app/repositorios.py"]
    M["Modelo<br/>app/models.py (SQLAlchemy)"]
    R --> S --> P --> M
  end
  M --> DB[(SQLite / PostgreSQL)]
  C["Configuração<br/>app/config.py ← variáveis de ambiente"] -.-> AvaliaMed
  H["/health + logs"] -.-> R
```

| Camada | Responsabilidade | Não pode |
|---|---|---|
| Apresentação (rotas + templates) | Ler a requisição, chamar o serviço, escolher a resposta | Conter regra de negócio ou SQL |
| Serviços | Validar e aplicar RN-01…RN-09, lançar `RegraNegocioError` | Conhecer HTTP/HTML |
| Repositórios | Consultas e gravação | Decidir regras |
| Modelo | Entidades e restrições de integridade (`UniqueConstraint`) | — |

**Consequência verificável:** `tests/test_servicos.py` testa todas as regras sem servidor HTTP; trocar
SQLite por PostgreSQL exige apenas mudar `AVALIAMED_DATABASE_URL` (ADR-002).

## 2. Tecnologias

| Item | Escolha | Justificativa |
|---|---|---|
| Linguagem | Python 3.11+ | Usada na disciplina; ecossistema de testes (pytest) |
| Framework web | Flask 3 (ADR-004) | Micro-framework: deixa a arquitetura em camadas explícita |
| ORM | Flask-SQLAlchemy | Independência de banco; restrições declarativas |
| Autenticação | Flask-Login + hash Werkzeug | Sessão segura sem reinventar criptografia |
| Banco | SQLite (dev/MVP) → PostgreSQL (produção) | ADR-002 |
| Testes | pytest + pytest-cov | Fixtures, parametrização, cobertura |
| CI | GitHub Actions (matriz Python 3.11–3.13) | Integrado ao repositório e aos PRs |

## 3. Visão de implantação

```mermaid
flowchart LR
  Dev[Máquina do desenvolvedor<br/>VS Code + venv] -- git push --> GH[GitHub]
  GH -- dispara --> CI[GitHub Actions<br/>pytest + cobertura]
  GH -- tag v1.0.0 --> REL[GitHub Release]
  REL -- deploy manual --> SRV[Servidor Python<br/>ex.: Render/Railway<br/>gunicorn + PostgreSQL]
```

## 4. Segurança (RNF-02)

- Senhas com hash (RN-01); mensagem de login genérica.
- Autorização por perfil (`admin_obrigatorio` → 403).
- Proteção contra *open redirect* no parâmetro `next` do login.
- Escape automático de HTML pelo Jinja2 (comentários não executam script).
- **Débito consciente:** CSRF ainda não implementado (US-10, risco R-04).
