---
type: concept
title: "Cdc"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-18
source_count: 4
tags: [cdc]
skill: tech-mentor-backend
status: stub
---

# Cdc

Stub criado durante sweep de lint (links quebrados) a partir de referências em 3 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/cdc-debezium]]: [[wiki/concepts/cdc]]
- Em [[wiki/sources/elasticsearch-opensearch]]: [[wiki/concepts/cdc]]
- Em [[wiki/sources/outbox-pattern]]: [[wiki/concepts/cdc]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Caso de Uso Serverless

[[wiki/sources/o-que-e-serverless-red-hat]] dá como exemplo de serverless observar mudanças num banco e aplicar funções a elas (checar qualidade, traduzir). É o padrão de reagir a mudanças do CDC, com funções no lugar de consumidores sempre ligados `[inferência]`.

## Key sources

- [[wiki/sources/cdc-debezium]]
- [[wiki/sources/elasticsearch-opensearch]]
- [[wiki/sources/outbox-pattern]]
- [[wiki/sources/o-que-e-serverless-red-hat]] — reagir a mudanças no banco como caso de uso serverless
