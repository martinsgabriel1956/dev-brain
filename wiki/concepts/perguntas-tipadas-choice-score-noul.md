---
type: concept
title: "Perguntas Tipadas: choice, score, no"
aliases: ["choice score no", "typed questions"]
date_created: 2026-10-08
date_updated: 2026-11-30
source_count: 2
tags: [ia, decisoes-tipadas, api, jev]
skill: tech-mentor-ai
status: draft
---

# Perguntas tipadas: choice, score, no

Três primitivas da API do [[wiki/entities/jev]] ([[wiki/concepts/system-one-model]]), enviadas junto com um **state** (só o contexto necessário) e avaliadas em paralelo na mesma chamada:

- **choice**: lista fechada de opções (qual time atende?), só escolhe entre as enviadas.
- **score**: valor numa escala conforme um critério (nível de frustração do cliente).
- **no** (`[external]` "noul"): sim/não como probabilidade (chamado urgente?).

Resposta: valor + `probabilities` + `confidence`, já no tipo do programa. Anatomia: state → questions → answers.

## Exemplo Com as Três Primitivas Juntas

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], uma única chamada classifica comentários do YouTube: choice com 8 categorias, score de urgência de 1 a 5 e Noul "é pedido de vídeo?". O autor diz que o choice aceita "até 259 opções" (não verificado). `[external]` Um artigo descreve o score como de 2 a 10 níveis verbais, devolvendo a média ponderada pela probabilidade ([arXiv 2609.32160](https://arxiv.org/pdf/2609.32160)).

## Key sources
- [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]]
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: choice 8 categorias + score 1–5 + Noul numa chamada
