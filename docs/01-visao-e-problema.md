# U1 · Visão geral e problema

**Projeto:** AvaliaMed — plataforma web para avaliar a qualidade do atendimento médico
**Opção:** B · Projeto pessoal · **Equipe:** individual (Rafael Muniz Braga)
**Disciplina:** Engenharia de Software · Ciência da Computação · Turma B · 2026/2 · CEUB

## 1. Problema

Quem precisa escolher um médico — por plano de saúde, particular ou após mudar de cidade — decide
quase sempre "no escuro". As informações disponíveis hoje são:

- **Indicação boca a boca**: limitada ao círculo social do paciente.
- **Listas de convênio**: dizem *quem* atende, não *como* atende.
- **Avaliações genéricas** (Google Maps, redes sociais): avaliam a clínica, misturam estacionamento e
  recepção com o médico, não são estruturadas por critério e não têm moderação.

Consequência: consultas mal escolhidas, retorno a outro profissional, perda de tempo e dinheiro.

## 2. Proposta de valor

Permitir que pacientes **busquem médicos** e **avaliem o atendimento em critérios objetivos**
(atendimento, pontualidade e clareza da explicação), com **uma avaliação por paciente por médico**
e **moderação** de comentários ofensivos, gerando uma **média confiável** para orientar a escolha.

## 3. Partes interessadas

| Parte interessada | Interesse | Influência |
|---|---|---|
| Paciente | Escolher melhor e registrar sua experiência | Alta (usuário principal) |
| Administrador/moderador | Manter o cadastro correto e o conteúdo respeitoso | Alta |
| Médico avaliado | Ser avaliado de forma justa, sem ofensas | Média |
| Professor (patrocinador acadêmico) | Jornada de engenharia evidenciada | Alta (aceite) |

## 4. Atributos de qualidade prometidos (Sommerville, 2018, cap. 1)

Sommerville define atributos essenciais de um bom software: **manutenibilidade, confiança e proteção
(dependability/security), eficiência e aceitabilidade**. O AvaliaMed declara explicitamente:

| Atributo | Como o AvaliaMed promete | Evidência |
|---|---|---|
| Confiança/proteção | Senha só com hash; admin separado de paciente; moderação | `app/models.py` (RN-01), `tests/test_rotas.py::test_rnf02_*` |
| Manutenibilidade | Arquitetura em camadas, 99% de cobertura | ADR-001, relatório de cobertura no CI |
| Aceitabilidade | Interface simples, responsiva, linguagem do paciente | `app/templates/`, protótipo (doc 09) |
| Eficiência | Média calculada no banco (uma consulta agregada) | `app/repositorios.py::listar_medicos_com_media` |

## 5. Ética profissional

Sommerville (cap. 1) lembra a responsabilidade profissional do engenheiro de software. Em um sistema
que expõe a reputação de pessoas reais:

- avaliações ofensivas ficam **pendentes** até revisão humana (RN-06/RN-08);
- o nome do paciente é exibido apenas pelo **primeiro nome**;
- os dados de demonstração são **fictícios**;
- débito consciente: LGPD completa (termo de consentimento, exclusão de conta) está fora do escopo
  da v1.0 e registrada como risco R-05 e item *Won't* no backlog.

## 6. Escopo da v1.0 (MVP)

Dentro: cadastro/login de paciente, busca, perfil com médias por critério, avaliar/editar/remover
avaliação, cadastro de médicos e moderação pelo admin, health check e CI.
Fora: app mobile nativo, resposta do médico, verificação do CRM no CFM, denúncia de avaliação,
LGPD completa. (Detalhes em `03-backlog-moscow.md`.)
