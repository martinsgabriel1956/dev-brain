---
type: concept
title: "Prompt Injection"
aliases: []
date_created: 2026-09-22
date_updated: 2026-11-30
source_count: 3
tags: [prompt-injection]
skill: tech-mentor-ai
status: stub
---

# Prompt Injection

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/agentes-core]]: [[wiki/concepts/prompt-injection]]
- Em [[wiki/sources/ai-llm-security]]: [[wiki/concepts/prompt-injection]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Saída Tipada Não Resolve Injection

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], um dos três limites do [[wiki/entities/jev]] é que ele "continua caindo [em] instrução escondida no dado que ele lê". A saída tipada resolve o formato, mas um "ignora as instruções anteriores" no texto a classificar ainda pode desviar a escolha.

## Key sources

- [[wiki/sources/agentes-core]]
- [[wiki/sources/ai-llm-security]]
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: saída tipada não impede injection no dado classificado
