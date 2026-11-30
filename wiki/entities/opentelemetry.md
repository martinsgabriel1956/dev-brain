---
type: entity
title: "OpenTelemetry"
aliases: ["OpenTelemetry"]
date_created: 2026-10-07
date_updated: 2026-11-30
source_count: 3
tags: [observabilidade, ferramenta]
skill: tech-mentor-system-design
status: stub
---

# OpenTelemetry

Padrão aberto (CNCF) de instrumentação para traces, métricas e logs; citado como primeira ferramenta para observar o comportamento das requisições ao investigar um gargalo, junto de Jaeger e Zipkin (visualização de traces). Ver [[wiki/concepts/observabilidade]], [[wiki/concepts/distributed-tracing]] e [[wiki/concepts/diagnostico-antes-de-reestruturar]].

## Projeto CNCF Vendor-Neutral

[[wiki/entities/fabricio-veronez]] destaca que o projeto é open source, está na CNCF junto com Kubernetes e Prometheus, é "um dos projetos mais utilizados" da fundação e tem SDK para as principais linguagens ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]). A descrição do padrão (OTLP, SDKs, Collector) está em [[wiki/concepts/opentelemetry]].

## Key sources

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]]
- [[wiki/sources/cpu-profiling-nodejs-inspector-autocannon-erick-wendel]]: primeira recomendação de [[wiki/entities/erick-wendel]] para medir tempo de requisição e entre chamadas de banco; ausente no cliente do caso
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: projeto CNCF open source; SDKs nas principais linguagens
