---
type: entity
title: "Jev"
aliases: ["jeev", "jv"]
date_created: 2026-10-08
date_updated: 2026-11-30
source_count: 3
tags: [produto, ia, system-one-model]
skill: tech-mentor-ai
status: stub
---

# Jev

Primeiro [[wiki/concepts/system-one-model]] da [[wiki/entities/typesafe-ai]]. Foundation model (não wrapper) que recebe estado + [[wiki/concepts/perguntas-tipadas-choice-score-noul]] e devolve decisões com probabilidade/confiança, treinado com [[wiki/concepts/rlcd]]. Casos citados: [[wiki/entities/vercel]] e [[wiki/entities/motherduck]]. Não gera texto. Inscrições fechadas por demanda na gravação.

## Segunda Fonte: Teste Caseiro e Calibração Contestada

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], um dev funcional lê o Jev como [[wiki/concepts/tornar-estados-invalidos-irrepresentaveis]] aplicado à IA. Ele lista os limites: só texto de entrada, ruim em matemática, prompt injection continua. Num teste caseiro com 34 comentários do YouTube, o Jev foi cerca de 4,5 vezes mais rápido que o Claude na mediana, sem nenhuma resposta fora do formato, com discordâncias nos comentários ambíguos. `[external]` A pesquisa independente de 2026 mostra calibração mista: boa dentro da distribuição, superconfiante em alguns cenários e empatada com regressão logística com temperatura. Ver [[wiki/concepts/calibracao-de-probabilidade]].

## Key sources
- [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]]

## Menção

[[wiki/sources/google-nao-esta-perdendo-corrida-ia-memory-caching-gemini-live]] cita o Jev como o assunto que dominou a conversa dos devs no dia do lançamento do [[wiki/entities/gemini-live]], ofuscando-o.

## Key Sources

- [[wiki/sources/google-nao-esta-perdendo-corrida-ia-memory-caching-gemini-live]] — citado como assunto que ofuscou o lançamento do Gemini Live
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: teste caseiro vs. Claude; calibração contestada por pesquisa externa
