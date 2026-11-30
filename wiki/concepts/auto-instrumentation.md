---
type: concept
title: "Auto Instrumentation"
aliases: []
date_created: 2026-09-22
date_updated: 2026-11-30
source_count: 3
tags: [auto-instrumentation]
skill: tech-mentor-infra
status: stub
---

# Auto Instrumentation

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/otel-collector-sampling]]: [[wiki/concepts/auto-instrumentation]]
- Em [[wiki/sources/otel-sdk]]: [[wiki/concepts/auto-instrumentation]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Contraponto: "A Melhor Forma é Via Código"

[[wiki/entities/fabricio-veronez]] cita "ferramentas de agentes" que instrumentam sem código, mas diz que a melhor forma é instrumentar via código e SDK ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]). `[skill: tech-mentor-infra]` A prática recomendada combina as duas: auto-instrumentação para bibliotecas (HTTP, banco, filas) e instrumentação manual para a lógica de negócio crítica.

## Key sources

- [[wiki/sources/otel-collector-sampling]]
- [[wiki/sources/otel-sdk]]
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: vídeo prefere SDK no código; a prática combina com zero-code
