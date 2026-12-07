# Processo de negócio em BPMN — "Avaliar médico"

**Arquivo-fonte:** [`diagramas/processo-avaliacao.bpmn`](diagramas/processo-avaliacao.bpmn) (BPMN 2.0 com
diagrama). Abre no **Bizagi Modeler** (*Arquivo › Importar › BPMN*), no Camunda Modeler ou em
<https://demo.bpmn.io> (arrastar o arquivo). O arquivo é gerado por `diagramas/gerar_bpmn.py`, o que
mantém o diagrama versionado como texto no Git (diferenças legíveis em pull requests).

**Ferramenta:** bpmn.io/Camunda Modeler em vez do Bizagi — padrão BPMN 2.0 idêntico, gratuito,
multiplataforma e com arquivo XML versionável; o artefato produzido é o mesmo exigido pela rubrica.

## Raias

| Raia | Responsabilidade |
|---|---|
| Paciente | Busca, abre o perfil, autentica-se se preciso e preenche a avaliação |
| Sistema AvaliaMed | Valida dados (RN-04, RN-06), detecta termo ofensivo, publica e recalcula a média (RN-07) |
| Administrador | Modera avaliações pendentes (RN-08) |

## Visão rápida (Mermaid — renderiza no GitHub)

```mermaid
flowchart LR
  subgraph Paciente
    A((Início)) --> B[Buscar médico] --> C[Abrir perfil] --> D{Autenticado?}
    D -- Não --> E[Entrar ou criar conta] --> F[Preencher notas e comentário]
    D -- Sim --> F
  end
  subgraph Sistema
    F --> G[Validar notas e comentário] --> H{Válido?}
    H -- Não --> F
    H -- Sim --> I{Termo ofensivo?}
    I -- Não --> P[Publicar avaliação]
    I -- Sim --> J[Registrar como pendente]
    P --> R[Recalcular média] --> Z((Publicada))
  end
  subgraph Administrador
    J --> K[Moderar] --> L{Aprovar?}
    L -- Aprovar --> P
    L -- Rejeitar --> X((Rejeitada))
  end
```

## Do processo ao sistema (rastreabilidade)

| Elemento BPMN | Requisito | Código |
|---|---|---|
| Buscar médico | RF-03, RN-09 | `servicos.buscar_medicos` |
| Está autenticado? | RF-02 | `@login_required` em `rotas/medicos.py` |
| Validar notas e comentário / Dados válidos? | RN-04, RN-06 | `servicos._validar_nota`, `servicos.avaliar_medico` |
| Contém termo ofensivo? | RN-06 | `servicos.precisa_moderacao` |
| Moderar / Aprovar? | RF-07, RN-08 | `servicos.moderar`, `rotas/admin.py` |
| Recalcular média | RN-07 | `servicos.resumo_medico`, `repositorios.listar_medicos_com_media` |
