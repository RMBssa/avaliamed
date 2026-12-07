# Modelo de dados

Implementação: [`app/models.py`](../app/models.py).

```mermaid
erDiagram
  USUARIOS ||--o{ AVALIACOES : "escreve"
  MEDICOS  ||--o{ AVALIACOES : "recebe"

  USUARIOS {
    int id PK
    string nome
    string email UK "RN-02"
    string senha_hash "RN-01"
    string perfil "paciente | admin"
    datetime criado_em
  }
  MEDICOS {
    int id PK
    string nome
    string crm "UK(crm, uf) RN-03"
    string uf
    string especialidade
    string cidade
    datetime criado_em
  }
  AVALIACOES {
    int id PK
    int paciente_id FK "UK(paciente_id, medico_id) RN-05"
    int medico_id FK
    int nota_atendimento "1-5 RN-04"
    int nota_pontualidade "1-5"
    int nota_explicacao "1-5"
    string comentario "<=500 RN-06"
    string status "pendente | aprovada | rejeitada"
    datetime criado_em
    datetime atualizado_em
  }
```

## Dicionário de dados resumido

| Tabela.campo | Tipo | Regra |
|---|---|---|
| usuarios.email | varchar(160) | único, minúsculas |
| usuarios.senha_hash | varchar(256) | hash Werkzeug; nunca a senha |
| medicos.(crm, uf) | varchar(10), char(2) | par único |
| avaliacoes.(paciente_id, medico_id) | int, int | par único — reforça RN-05 no próprio banco |
| avaliacoes.status | varchar(20) | só `aprovada` entra na média (RN-07) |

**Decisão:** a média **não é armazenada**; é calculada por consulta agregada (`AVG`). Evita
inconsistência entre média gravada e avaliações (e o custo é baixo para o volume do MVP). Se o volume
crescer, a evolução prevista é uma coluna materializada atualizada na mesma transação.
