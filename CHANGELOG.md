# Changelog

Formato baseado em *Keep a Changelog*; versionamento semântico.

## [1.0.1] — não publicada

### Segurança
- DEF-06: removidas a senha padrão do admin, a senha dos pacientes demo e a `SECRET_KEY` padrão. O `seed`
  gera senhas aleatórias, e a aplicação não sobe com `AVALIAMED_ENV=producao` sem `AVALIAMED_SECRET_KEY` (ADR-005).

### Adicionado
- Aviso de dados fictícios no rodapé de todas as páginas.

## [1.0.0] — 2026-12

### Adicionado
- Cadastro e login de pacientes com senha em hash (US-01, US-02).
- Busca de médicos por nome, especialidade e cidade, com ranking pela média (US-03).
- Avaliação em três critérios com comentário; uma avaliação por paciente/médico (US-04).
- Edição e remoção da própria avaliação (US-05).
- Cadastro de médicos com validação de CRM/UF (US-06).
- Moderação de avaliações com termos ofensivos (US-07).
- Endpoint `/health`, logs de eventos de negócio, configuração por variáveis de ambiente.
- Pipeline CI (GitHub Actions) com gate de cobertura de 85%.

### Corrigido
- DEF-01 conexões SQLite não liberadas nos testes.
- DEF-03 data das avaliações exibida em UTC.
- DEF-04 plural "avaliaçãoões".
- DEF-05 média divergente entre busca e perfil do médico.

### Conhecido
- DEF-02 acentuação de logs no console do Windows.
- CSRF não implementado (US-10, risco R-04).
