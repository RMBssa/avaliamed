# Release, sustentação e roteiro de retomada

Fundamentação: Sommerville (2018), cap. 9 — Evolução de software (manutenção, sistemas legados,
custo pós-entrega) e cap. 25 — Gerenciamento de configuração (versões, construção, mudanças, releases).

## 1. Release v1.0.0

| Elemento | Definição |
|---|---|
| Versão | `v1.0.0` (versionamento semântico: MAJOR.MINOR.PATCH) — constante `VERSAO` em `app/config.py` |
| Tag | `git tag -a v1.0.0` em `main` **somente com o CI verde** |
| Notas | `CHANGELOG.md` → copiadas para a GitHub Release |
| Rastreabilidade | tag → commit → PRs mesclados → issues/US → requisitos (matriz da Ficha 3) |
| Verificação | `GET /health` retorna `{"status":"ok","banco":"ok","versao":"1.0.0"}` |

## 2. Roteiro mínimo para publicar

1. Garantir CI verde em `main` e atualizar `CHANGELOG.md`.
2. `git tag -a v1.0.0 -m "AvaliaMed v1.0.0"` e `git push origin v1.0.0`.
3. Criar a GitHub Release a partir da tag, colando as notas do CHANGELOG.
4. No servidor (ex.: Render/Railway), definir `AVALIAMED_ENV=producao`, `AVALIAMED_SECRET_KEY` (aleatória, nunca versionada),
   `AVALIAMED_ADMIN_SENHA`, `AVALIAMED_DATABASE_URL` (PostgreSQL)
   e executar `pip install -r requirements.txt gunicorn`, `flask --app app seed`,
   `gunicorn "app:create_app()"`.
5. Verificar `/health` e o fluxo buscar → avaliar → moderar.

**Critério para declarar a release disponível:** tag publicada, `/health` = 200 com a versão correta
e fluxo principal executado sem erro em ambiente limpo.

## 3. Rollback e recuperação

- **Código:** reimplantar a tag anterior (`git checkout v0.x.y`) — cada release é imutável.
- **Dados:** SQLite → copiar o arquivo `instance/avaliamed.db` antes de cada atualização;
  PostgreSQL → `pg_dump` antes do deploy.
- **Falha no meio da implantação:** o servidor antigo continua no ar até o `/health` do novo responder
  (implantação com verificação de saúde do provedor).

## 4. Roteiro de retomada (handover)

Para quem assumir o AvaliaMed **sem apoio oral**:

1. **Entender o porquê:** `docs/01-visao-e-problema.md` e `docs/04-processo-bpmn.md` (10 min).
2. **Entender as regras:** `docs/02-requisitos.md` — toda regra RN-xx está em `app/servicos.py`
   com o mesmo identificador em comentário e teste.
3. **Rodar:** seguir o README (seção "Como executar"); meta: sistema no ar em ≤ 15 min.
4. **Entender as decisões difíceis de reverter:** `docs/adr/` (camadas, banco, moderação, framework).
5. **Primeira mudança segura:** escolher um item *Could* do backlog (ex.: US-09), criar branch,
   escrever o teste primeiro, abrir PR. O CI impede regressão.
6. **Pendências conhecidas:** riscos abertos/aceitos em A07 (R-03, R-04, R-05) e DEF-02.

## 5. Plano de manutenção

| Tipo (Sommerville, cap. 9) | Exemplo no AvaliaMed | Gatilho |
|---|---|---|
| Corretiva | Defeitos registrados como issues | Issue com rótulo `bug` |
| Adaptativa | Migrar para PostgreSQL; atualizar Flask | Deploy em produção; alerta de segurança |
| Perfectiva | US-08 (denúncia), US-09 (filtro por nota), US-10 (CSRF) | Priorização do backlog |
