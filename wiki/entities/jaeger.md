---
type: entity
title: "Jaeger"
aliases: ["jaeger tracing", "jaegertracing"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_count: 1
tags: [distributed-tracing, observabilidade, open-source, uber, cncf]
skill: tech-mentor-backend
status: stub
---

# Jaeger

Sistema open source de [[wiki/concepts/distributed-tracing]], usado na wiki como backend que recebe e mostra traces (OpenTelemetry → Collector → Jaeger). `[external]` Foi criado na [[wiki/entities/uber]] e doado à CNCF (https://www.jaegertracing.io/).

No post da DOMA ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]), uma visualização do Jaeger mostra o grafo de microsserviços da Uber em meados de 2018, como prova visual da complexidade que motivou a [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]].

## Key sources

- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — grafo da arquitetura da Uber (2018) no Jaeger
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]] — demo A → B → C
