# Diagramas UML

Fundamentação: Sommerville (2018), cap. 5 — Modelagem de sistemas (modelos de contexto, interação,
estruturais e comportamentais). Diagramas em Mermaid: versionados como texto e renderizados pelo
GitHub (ferramenta equivalente a Astah/draw.io, mesmo artefato).

## 1. Casos de uso (modelo de interação)

```mermaid
flowchart LR
  V([Visitante])
  P([Paciente])
  A([Administrador])
  subgraph AvaliaMed
    UC1((Buscar médicos))
    UC2((Ver perfil e médias))
    UC3((Criar conta))
    UC4((Entrar/Sair))
    UC5((Avaliar médico))
    UC6((Editar/remover avaliação))
    UC7((Cadastrar médico))
    UC8((Moderar avaliações))
  end
  V --- UC1 & UC2 & UC3
  P --- UC4 & UC5 & UC6
  A --- UC4 & UC7 & UC8
  P -. herda .-> V
  UC5 -. "«include»" .-> UC4
```

## 2. Diagrama de classes (modelo estrutural)

```mermaid
classDiagram
  class Usuario {
    +int id
    +str nome
    +str email
    -str senha_hash
    +str perfil
    +definir_senha(senha)
    +verificar_senha(senha) bool
    +is_admin bool
  }
  class Medico {
    +int id
    +str nome
    +str crm
    +str uf
    +str especialidade
    +str cidade
  }
  class Avaliacao {
    +int nota_atendimento
    +int nota_pontualidade
    +int nota_explicacao
    +str comentario
    +str status
    +nota_geral() float
  }
  class servicos {
    <<module>>
    +cadastrar_paciente()
    +autenticar()
    +cadastrar_medico()
    +buscar_medicos()
    +resumo_medico()
    +avaliar_medico()
    +excluir_minha_avaliacao()
    +moderar()
    +precisa_moderacao()
  }
  class repositorios {
    <<module>>
    +listar_medicos_com_media()
    +buscar_avaliacao_do_paciente()
    +listar_avaliacoes_pendentes()
    +salvar()
  }
  class RegraNegocioError
  Usuario "1" --> "0..*" Avaliacao : escreve
  Medico "1" --> "0..*" Avaliacao : recebe
  servicos ..> repositorios : usa
  servicos ..> RegraNegocioError : lança
  repositorios ..> Usuario
  repositorios ..> Medico
  repositorios ..> Avaliacao
```

## 3. Sequência — avaliar médico (US-04)

```mermaid
sequenceDiagram
  actor P as Paciente
  participant R as rotas/medicos.py
  participant S as servicos.py
  participant Rp as repositorios.py
  participant DB as Banco
  P->>R: POST /medicos/{id}/avaliar (notas, comentário)
  R->>R: @login_required
  R->>S: avaliar_medico(usuario, id, notas, comentário)
  S->>Rp: buscar_medico(id)
  Rp->>DB: SELECT médico
  S->>S: validar notas (RN-04) e tamanho (RN-06)
  alt inválido
    S-->>R: RegraNegocioError
    R-->>P: redireciona com mensagem de erro
  else válido
    S->>S: precisa_moderacao(comentário)?
    S->>Rp: buscar_avaliacao_do_paciente (RN-05)
    S->>Rp: salvar(avaliação aprovada | pendente)
    Rp->>DB: INSERT/UPDATE
    S-->>R: Avaliacao
    R-->>P: "publicada" ou "enviada para moderação"
  end
```

## 4. Máquina de estados — Avaliação (modelo comportamental)

```mermaid
stateDiagram-v2
  [*] --> Aprovada: enviada sem termo ofensivo
  [*] --> Pendente: enviada com termo ofensivo
  Pendente --> Aprovada: admin aprova
  Pendente --> Rejeitada: admin rejeita
  Aprovada --> Aprovada: paciente reavalia (sem ofensa)
  Aprovada --> Pendente: paciente reavalia (com ofensa)
  Rejeitada --> Aprovada: paciente reavalia (sem ofensa)
  Aprovada --> [*]: paciente remove
  Pendente --> [*]: paciente remove
  Rejeitada --> [*]: paciente remove
```

Transição proibida testada: moderar avaliação que **não** está pendente
(`test_rn08_nao_modera_avaliacao_ja_aprovada`).
