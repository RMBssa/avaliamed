# Protótipo de interface

O protótipo evoluiu de **esboço de navegação** (abaixo) para **protótipo funcional** — os próprios
templates Jinja em `app/templates/`. As capturas foram feitas com o sistema executando localmente
com os dados fictícios do `flask --app app seed`.

## Mapa de navegação

```mermaid
flowchart LR
  Busca["/ · Busca e ranking"] --> Perfil["/medicos/{id} · Perfil + avaliar"]
  Perfil -->|não logado| Login["/login"]
  Login --> Perfil
  Busca --> Cadastro["/cadastro"]
  Admin["/admin/medicos · Cadastro de médicos"] --- Mod["/admin/moderacao · Moderação"]
```

## Telas e requisitos atendidos

| Tela | Requisitos | Captura |
|---|---|---|
| Busca com filtros e ranking por média | RF-03, RN-09 | ![Busca](prototipo/01-busca.jpg) |
| Perfil com médias por critério e formulário de avaliação | RF-04, RF-05, RN-04, RN-05, RN-07 | ![Perfil](prototipo/02-perfil-e-avaliacao.jpg) |
| Moderação de avaliação com termo ofensivo | RF-07, RN-06, RN-08 | ![Moderação](prototipo/03-moderacao.jpg) |
| Layout em celular | RNF-05 | ![Celular](prototipo/04-celular.jpg) |
| Aviso de dados fictícios no rodapé (todas as páginas) | Ética/LGPD (R-02, R-05) | ![Aviso](prototipo/05-aviso-rodape.jpg) |

## Decisões de interface

- **Três critérios separados** em vez de uma nota única: deixam claro *o que* foi bom ou ruim
  (um médico pode ser ótimo na explicação e ruim em pontualidade).
- **Estrelas + número** (ex.: ★★★★☆ 4.4): leitura rápida e valor exato.
- **Médico sem avaliação** mostra "Sem avaliações" em vez de 0 estrelas, para não parecer nota baixa.
- **Formulário vem preenchido** quando o paciente já avaliou (RN-05 visível ao usuário).
- Exibe apenas o **primeiro nome** do paciente (privacidade).
- **Aviso permanente de dados fictícios** no rodapé, para que ninguém confunda a demonstração com avaliações reais de médicos.
