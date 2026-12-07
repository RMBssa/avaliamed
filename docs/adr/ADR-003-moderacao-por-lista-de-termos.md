# ADR-003 · Moderação por lista de termos + revisão humana

**Status:** aceita · **Data:** nov/2026

## Contexto e problema
Avaliações são sobre pessoas reais. Publicar ofensas expõe o médico e o projeto. Bloquear tudo para
revisão prévia, por outro lado, atrasa a publicação e sobrecarrega o único moderador.

## Decisão
Publicar automaticamente avaliações sem termos ofensivos; quando o comentário contém palavra de uma
lista (`TERMOS_MODERACAO`, comparação por palavra inteira, sem acento e sem diferenciar maiúsculas),
a avaliação fica **pendente**, fora da média, até o administrador aprovar ou rejeitar (RN-06, RN-07, RN-08).

## Alternativas analisadas
1. **Moderação prévia de tudo** — seguro, mas inviável para um moderador e ruim para o usuário.
2. **Classificador de linguagem tóxica (IA/serviço externo)** — mais preciso, porém adiciona custo,
   dependência externa e envio de dados pessoais a terceiros. Registrado como evolução futura.
3. **Sem moderação** — inaceitável eticamente (Sommerville, cap. 1, responsabilidade profissional).

## Justificativa
SOMMERVILLE (2018), cap. 1 (ética e responsabilidade profissional) e cap. 4 (requisitos de
proteção/segurança derivados de riscos). Solução mínima que reduz o risco R-02 com custo baixo.

## Consequências positivas
Regra simples, determinística e 100% testada.

## Riscos e consequências negativas
Falsos negativos (ofensa com grafia criativa) e lista a manter. Mitigação futura: denúncia por
usuários (US-08).

## Verificação na prática
`test_rn06_termo_ofensivo_vai_para_moderacao`, `test_rn06_palavra_contida_nao_dispara_moderacao`,
`test_rn07_media_considera_apenas_aprovadas`.
