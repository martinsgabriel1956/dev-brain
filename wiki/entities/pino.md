---
type: entity
title: "Pino"
aliases: ["pino", "Pino.js", "pinojs"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 2
tags: [nodejs, logging, biblioteca, performance, producao]
skill: lang-dynamic
status: stub
---

# Pino

Logger para [[wiki/entities/nodejs]] que escreve JSON, voltado a produção. [[wiki/entities/erick-wendel]] o recomenda em dois vídeos: como "o mais veloz da atualidade" ([[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]) e como troca para o `console.log` síncrono ([[wiki/sources/5-dicas-performance-javascript]]).

## Pino ou Winston

`[skill: lang-dynamic]` O Pino é 5 a 6 vezes mais rápido que o Winston, tem JSON nativo e já vem no Fastify. O Winston é mais flexível, com transports customizados. Recomendação da skill: Pino em projeto novo, Winston em migração gradual de legado. O número não foi medido aqui.

## Modo assíncrono

Com `pino.destination({ sync: false })`, o Pino acumula mensagens num buffer e escreve em blocos maiores. O preço é poder perder as últimas mensagens se o sistema cair. Em AWS Lambda, a documentação manda usar `sync: true` ([external](https://github.com/pinojs/pino/blob/main/docs/asynchronous.md)).

## Relacionados

[[wiki/concepts/logging-estruturado]] · [[wiki/concepts/logs-em-producao]] · [[wiki/concepts/event-loop-performance-js]] · [[wiki/entities/debug-npm]]

## Key Sources

- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: recomendado para produção, ao lado do Winston
- [[wiki/sources/5-dicas-performance-javascript]]: troca para o `console.log` síncrono
