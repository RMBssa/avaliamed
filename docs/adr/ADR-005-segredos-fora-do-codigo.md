# ADR-005 · Nenhum segredo ou senha padrão no código

**Status:** aceita · **Data:** dez/2026 · **Origem:** DEF-06

## Contexto e problema
Na v1.0.0 o repositório público continha a senha padrão do administrador do `seed`, a senha dos
pacientes de demonstração (no código e no README) e uma `SECRET_KEY` padrão em `app/config.py`.
Não havia dados reais expostos, mas qualquer implantação feita sem configurar as variáveis teria
**credenciais conhecidas por qualquer leitor do repositório**. Isso permitiria entrar como
administrador ou forjar o cookie de sessão. O risco é classificado pela OWASP como *credenciais
padrão* (A07 — Falhas de identificação e autenticação).

## Decisão
1. O `seed` lê `AVALIAMED_ADMIN_SENHA` e `AVALIAMED_DEMO_SENHA`. Na ausência delas, **gera senhas
   aleatórias** (`secrets.token_urlsafe`) e as mostra uma única vez no terminal. Senha definida por
   variável nunca é impressa.
2. Não existe `SECRET_KEY` padrão. Com `AVALIAMED_ENV=producao` e sem `AVALIAMED_SECRET_KEY`, a
   aplicação **recusa iniciar** (`SegredoAusenteError`). Em desenvolvimento, usa uma chave aleatória por processo.
3. README e `.env.example` não trazem nenhum valor secreto.
4. Um teste (`test_def06_codigo_nao_contem_senhas_ou_chaves_padrao`) impede que as senhas antigas voltem ao código.

## Alternativas analisadas
1. **Manter as senhas e avisar no README "troque em produção"**: depende de alguém lembrar. Descartada.
2. **Reescrever o histórico do Git para apagar as senhas antigas**: complexo, invalida os hashes e a
   tag v1.0.0 e não traz ganho real. As senhas antigas não protegem nada, porque nenhum ambiente as
   usa e o código atual não as aceita mais. Descartada.
3. **Usar um cofre de segredos (Vault, secrets do provedor)**: é o destino natural em produção, mas
   desproporcional para o MVP. As variáveis de ambiente já são a interface que esses cofres usam.

## Justificativa
SOMMERVILLE (2018), **cap. 25 — Gerenciamento de configuração**: a configuração de cada ambiente deve
ficar separada do código versionado. **Cap. 13 — Engenharia de proteção (security engineering)**:
falhar de modo seguro (*fail-secure*) e evitar credenciais conhecidas.

## Consequências positivas
- O código publicado não contém nenhum segredo utilizável.
- Uma implantação mal configurada falha logo ao iniciar, em vez de subir vulnerável.

## Riscos e consequências negativas
- Quem rodar o `seed` precisa anotar as senhas geradas. Se perder, basta apagar
  `instance/avaliamed.db` e rodar de novo (documentado no README).
- Em desenvolvimento sem chave definida, as sessões expiram a cada reinício do servidor.

## Verificação na prática
Testes `test_def06_*` (6 testes). Em produção: subir sem `AVALIAMED_SECRET_KEY` deve falhar com mensagem clara.
