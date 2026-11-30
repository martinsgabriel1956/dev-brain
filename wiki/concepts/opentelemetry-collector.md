---
type: concept
title: "OpenTelemetry Collector"
aliases: ["OTel Collector", "Collector", "otelcol", "coletor OpenTelemetry"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 1
tags: [observabilidade, opentelemetry, otlp, otel-collector, telemetria]
skill: tech-mentor-infra
status: stub
---

# OpenTelemetry Collector

Componente central do [[wiki/concepts/opentelemetry|OpenTelemetry]]. Recebe métricas, logs e traces das aplicações (em geral por OTLP), processa os dados e os exporta no formato de cada backend: Prometheus, Loki, Jaeger/Tempo, Datadog, Dynatrace. Com ele, o destino fica "transparente pra minha aplicação", e trocar de ferramenta deixa de exigir reinstrumentar ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]).

## Por que não pular

Mandar telemetria direto da aplicação para cada backend é o erro de arquitetura mais comum nessa stack ([[wiki/concepts/observabilidade]]). O Collector centraliza formato, roteamento e transformação, e é onde mora o tail sampling ([[wiki/sources/otel-collector-sampling]]).

## Estrutura

`[skill: tech-mentor-infra]` O Collector se configura como pipelines por sinal, com três estágios:

- **Receivers:** a entrada (`otlp` nas portas 4317/gRPC e 4318/HTTP, `prometheus`, `hostmetrics`).
- **Processors:** o tratamento no meio (`batch`, `memory_limiter`, `tail_sampling`, `filter`, `transform`/OTTL).
- **Exporters:** a saída (`otlp/jaeger`, `prometheus`/remote write, `loki`, exporters de fornecedores).

Implantação: como **agente** (DaemonSet, um por nó, bom para logs e métricas do host) ou como **gateway** (Deployment centralizado, necessário para tail sampling, que precisa ver o trace inteiro).

## Na prática

Na demo de [[wiki/entities/fabricio-veronez]], três apps Python mandam OTLP para um Collector rodando no Docker Compose, que exporta para Prometheus, Loki e Jaeger, visualizados no Grafana. A configuração ficou fora do vídeo ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]).

## Key Sources

- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: o Collector como centralizador; demo com Prometheus, Loki e Jaeger.
- [[wiki/sources/otel-collector-sampling]]: pipeline e tail sampling.
