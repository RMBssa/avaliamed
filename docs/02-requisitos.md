# U3 · Requisitos

Fundamentação: Sommerville (2018), cap. 4 — Engenharia de requisitos (requisitos funcionais, não
funcionais, histórias de usuário e gestão/rastreabilidade); Pressman e Maxim (2021) — engenharia de
requisitos na parte de modelagem.

**Técnicas de elicitação usadas:** observação do próprio problema (escolha de médico por convênio),
análise de soluções existentes (Google Maps, sites de agendamento) e cenários de uso derivados da
experiência pessoal como paciente. *(A validar antes da defesa: conversa rápida com 2–3 potenciais
usuários, registrando aqui o que mudou nos requisitos.)* O processo resultante está modelado em BPMN (`04-processo-bpmn.md`).

## 1. Mapa de requisitos

```mermaid
mindmap
  root((AvaliaMed))
    Conta
      RF-01 Cadastrar paciente
      RF-02 Autenticar
      RN-01 Senha com hash
      RN-02 E-mail único
    Médicos
      RF-03 Buscar e ver perfil
      RF-06 Cadastrar médico (admin)
      RN-03 CRM/UF válido e único
      RN-09 Ranking por média
    Avaliação
      RF-04 Avaliar
      RF-05 Editar/remover
      RN-04 Notas 1-5 em 3 critérios
      RN-05 Uma por paciente/médico
      RN-06 Comentário ≤500 e moderação
      RN-07 Média só de aprovadas
    Moderação
      RF-07 Moderar pendentes
      RN-08 Só admin modera
    Não funcionais
      RNF-01 Testes e CI
      RNF-02 Segurança de acesso
      RNF-03 Observabilidade
      RNF-04 Configuração externa
      RNF-05 Responsividade
```

## 2. Requisitos funcionais

| ID | Requisito | Prioridade |
|---|---|---|
| RF-01 | O paciente cria conta com nome, e-mail e senha | M |
| RF-02 | O usuário entra e sai do sistema | M |
| RF-03 | Qualquer visitante busca médicos (nome, especialidade, cidade) e vê o perfil com médias | M |
| RF-04 | O paciente autenticado avalia um médico em 3 critérios, com comentário opcional | M |
| RF-05 | O paciente edita ou remove a própria avaliação | S |
| RF-06 | O administrador cadastra médicos | M |
| RF-07 | O administrador aprova ou rejeita avaliações pendentes | S |

## 3. Regras de negócio

| ID | Regra |
|---|---|
| RN-01 | A senha nunca é armazenada em texto puro (hash PBKDF2/scrypt do Werkzeug) |
| RN-02 | O e-mail é único (comparação sem diferenciar maiúsculas) |
| RN-03 | CRM com 4 a 6 dígitos, UF brasileira válida, e o par (CRM, UF) é único |
| RN-04 | Notas inteiras de 1 a 5 em atendimento, pontualidade e explicação; nota geral = média dos três |
| RN-05 | Cada paciente tem no máximo uma avaliação por médico; reavaliar substitui a anterior |
| RN-06 | Comentário até 500 caracteres; com termo ofensivo da lista, a avaliação fica **pendente** |
| RN-07 | Médias e listagens consideram apenas avaliações **aprovadas** |
| RN-08 | Somente administrador modera, e somente avaliações pendentes |
| RN-09 | A busca ordena pela maior média; médicos sem avaliação vêm por último |

## 4. Requisitos não funcionais

| ID | Requisito | Como é verificado |
|---|---|---|
| RNF-01 | Suíte automatizada executa a cada push, cobertura mínima de 85% | GitHub Actions (`--cov-fail-under=85`) |
| RNF-02 | Rotas de admin retornam 403 para pacientes; login não redireciona para domínio externo | `test_rnf02_*` |
| RNF-03 | Endpoint `/health` informa estado do banco e versão; eventos de negócio são registrados em log | `test_rnf03_health_check` |
| RNF-04 | Segredos e URL do banco vêm de variáveis de ambiente | `app/config.py`, `.env.example` |
| RNF-05 | Interface utilizável em tela de celular (≥ 360 px) | CSS responsivo, verificação manual |

## 5. Histórias de usuário com critérios de aceitação

**US-01 · Criar conta (RF-01, RN-01, RN-02)**
*Como* paciente, *quero* criar uma conta *para* poder avaliar médicos.
- Dado e-mail novo e senha ≥ 8 caracteres, quando envio o formulário, então a conta é criada e já estou logado.
- Dado um e-mail já cadastrado, quando envio, então vejo "Já existe uma conta com este e-mail".
- A senha gravada no banco não é igual à digitada.

**US-02 · Entrar (RF-02)**
*Como* paciente, *quero* entrar com e-mail e senha *para* acessar minhas avaliações.
- Credenciais corretas → página inicial com "Olá, <nome>".
- Senha errada → mensagem genérica "E-mail ou senha incorretos" (não revela qual campo errou).

**US-03 · Buscar médico (RF-03, RN-09)**
*Como* visitante, *quero* buscar médicos por nome, especialidade ou cidade *para* comparar opções.
- Resultados mostram média em estrelas e número de avaliações.
- Mais bem avaliados aparecem primeiro; sem avaliação aparecem por último com "Sem avaliações".
- Busca sem resultados mostra "Nenhum médico encontrado".

**US-04 · Avaliar médico (RF-04, RN-04, RN-05, RN-06)**
*Como* paciente logado, *quero* dar notas de 1 a 5 em três critérios e comentar *para* orientar outros pacientes.
- Nota fora de 1–5 é rejeitada com mensagem clara.
- Comentário com mais de 500 caracteres é rejeitado.
- Se já avaliei o médico, o formulário vem preenchido e a nova avaliação substitui a antiga.
- Visitante não logado é enviado para a tela de login.

**US-05 · Editar/remover minha avaliação (RF-05)**
*Como* paciente, *quero* remover minha avaliação *para* corrigir uma experiência registrada por engano.
- Após remover, ela não aparece no perfil e a média é recalculada.

**US-06 · Cadastrar médico (RF-06, RN-03)**
*Como* administrador, *quero* cadastrar médicos *para* que possam ser avaliados.
- CRM inválido ou duplicado na mesma UF é rejeitado; o mesmo número em outra UF é aceito.

**US-07 · Moderar (RF-07, RN-06, RN-07, RN-08)**
*Como* administrador, *quero* revisar avaliações com termos ofensivos *para* manter o respeito.
- Avaliações pendentes não entram na média nem aparecem no perfil.
- Aprovar publica e recalcula a média; rejeitar oculta definitivamente.
- Paciente que tenta acessar `/admin/*` recebe 403.

A ligação de cada história com código e teste está na matriz de rastreabilidade
(`docs/fichas/caderno-de-dinamicas-preenchido.md`, Ficha 3).
