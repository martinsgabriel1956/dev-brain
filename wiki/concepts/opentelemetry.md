---
type: concept
title: "OpenTelemetry"
aliases: ["OTel", "Open Telemetry", "OpenTelemetry (padrão)"]
date_created: 2026-09-22
date_updated: 2026-11-30
source_count: 5
tags: [opentelemetry, observabilidade, otlp, instrumentacao, telemetria, vendor-lock-in]
skill: tech-mentor-infra
status: draft
---

# OpenTelemetry

Padrão aberto que unifica a instrumentação e o envio dos três sinais de [[wiki/concepts/observabilidade]] (métricas, logs e traces). A ideia é instrumentar uma vez e exportar para qualquer backend. Para o projeto CNCF em si, ver [[wiki/entities/opentelemetry]].

## Instrumentação e telemetria

[[wiki/entities/fabricio-veronez]] separa duas etapas ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]):
- **Instrumentação:** adicionar código, SDK ou agente para coletar e expor os dados.
- **Telemetria:** coletar e enviar os dados a uma ferramenta.

O OpenTelemetry padroniza as duas.

## O problema que resolve

Sem padrão, cada backend (Prometheus, Zabbix, Datadog, Elastic Stack) tem SDK e formato próprios, muitas vezes um por pilar. A curva de aprendizado é alta e trocar de ferramenta "muitas vezes até inviabiliza" ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]). É uma forma de [[wiki/concepts/vendor-lock-in-cloud|lock-in]] de observabilidade.

## As peças

1. **Especificação:** inclui o protocolo **OTLP** e as **semantic conventions**, a nomenclatura padronizada de atributos. O vídeo diz "principalmente de trace", mas elas cobrem também métricas, logs e recursos.
2. **SDKs por linguagem:** Python, Java, .NET/C#, PHP, Node e outras, com *providers* de trace, métricas e log. Podem ser combinados com [[wiki/concepts/auto-instrumentation|auto-instrumentação]] zero-code.
3. **[[wiki/concepts/opentelemetry-collector|Collector]]:** recebe OTLP, transforma e exporta para cada backend.

O fluxo fica: aplicação → SDK → OTLP → Collector → Prometheus / Loki / Jaeger (ou fornecedor SaaS). Como os principais fornecedores aceitam OTLP direto, trocar de backend vira mudança de configuração no Collector, não reinstrumentação ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]).

## O que costuma ficar de fora das introduções

`[skill: tech-mentor-infra]`
- **Sampling:** head-based no SDK ou tail-based no Collector, que é o recomendado em produção ([[wiki/sources/otel-collector-sampling]]).
- **Correlação entre sinais:** `trace_id` e `span_id` nos logs ([[wiki/concepts/logging-estruturado]]).
- **Propagação de contexto:** o cabeçalho W3C `traceparent`, que une os spans num trace ([[wiki/concepts/distributed-tracing]]).

## Contexto das citações anteriores

Esta página nasceu como stub de lint, a partir de [[wiki/sources/distributed-tracing]] (padrão de instrumentação), [[wiki/sources/otel-collector-sampling]] e [[wiki/sources/otel-sdk]]. A primeira fonte dedicada ao conceito é [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]].

## Key sources

- [[wiki/sources/distributed-tracing]]
- [[wiki/sources/otel-collector-sampling]]
- [[wiki/sources/otel-sdk]]
- [[wiki/sources/cpu-profiling-nodejs-inspector-autocannon-erick-wendel]]: recomendado como primeira opção de visibilidade; sem ele no cliente, o autor caiu para [[wiki/concepts/cpu-profiling]] com `node:inspector`.
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: introdução dedicada (instrumentação vs. telemetria, OTLP, SDK, Collector), com demo de três apps Python, Prometheus, Loki, Jaeger e Grafana.
