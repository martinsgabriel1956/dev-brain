---
type: concept
title: "Distributed Tracing"
aliases: ["tracing distribuído", "opentelemetry", "spans", "trace context"]
date_created: 2026-04-23
date_updated: 2026-12-09
source_count: 10
tags: [distributed-tracing, observabilidade, opentelemetry, jaeger, spans, w3c-trace-context]
skill: tech-mentor-infra
status: draft
---

# Distributed Tracing

Técnica de observabilidade que registra o caminho completo de um request por múltiplos serviços, mostrando latência por etapa.

**Conceitos:** Trace (fluxo completo end-to-end) → Spans (unidade de trabalho com duração) → traceparent (W3C padrão de propagação entre serviços).

**Padrão de instrumentação:** OpenTelemetry SDK → OTel Collector → Jaeger ou Grafana Tempo.

**HttpInstrumentation** propaga `traceparent` automaticamente em todo axios/fetch — sem mudar código de negócio.

**Sampling obrigatório:** não rastreie 100% das requests. Overhead ~5%; usar tail-based sampling.

**Quando usar:** > 2–3 serviços em cadeia. Abaixo disso, APM + logs estruturados são suficientes.

## OpenTelemetry é padrão, não ferramenta de um vendor

O SDK do OpenTelemetry é a mesma peça usada por baixo de quase todo o mercado de observabilidade — New Relic, Splunk, Google, Amazon, Grafana e Datadog contribuem para o mesmo projeto, mesmo mantendo cada um sua própria ferramenta de coleta/visualização por trás. Isso é o que permite trocar de backend (ex. Datadog → Grafana Tempo) sem reinstrumentar a aplicação.

## Instrumentação de bibliotecas, não só de rotas

Instrumentação não se limita a endpoints HTTP: pacotes de instrumentação existem para bibliotecas de baixo nível (ex. `fs`, query builders como Knex, clientes de cache como Redis). Cada operação dessas vira automaticamente um span no trace — o que já revelou, em um caso relatado, um pacote compartilhado entre microsserviços travando o event loop do Node.js, corrigido com ganho de ~50% de velocidade após a atualização do pacote.

## Uso por IA para correlação automática

Traces (junto com métricas e logs) alimentam agentes de IA conectados via MCP a backends de observabilidade (ex. Grafana MCP), que correlacionam os três sinais automaticamente para achar causa raiz — inclusive apontando a linha de código exata — sem que um humano precise cruzar `traceId` manualmente entre bases. Ver [[wiki/concepts/investigacao-de-incidentes-com-ia-e-mcp]].

## Query languages fragmentadas por ferramenta

Diferente do formato de dado (padronizado pelo OpenTelemetry), a linguagem de consulta sobre traces e métricas não é: cada plataforma tem a sua (PromQL no ecossistema Prometheus/Grafana, LogQL para Loki, etc.). Isso é citado como uma barreira de aprendizado real ao trocar de ferramenta de observabilidade, mesmo com dados portáveis.

## Motivação: Debug em Fluxos Assíncronos

Segundo [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]], a falta de ordem visível entre serviços na [[wiki/concepts/comunicacao-assincrona]] torna o debug difícil; rastreabilidade é a mitigação prometida pelo autor (sem ferramenta específica).

## Demo A → B → C no Jaeger

Em [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]], três réplicas de um app Python se chamam em cadeia, com latência e erro simulados. No Jaeger aparecem as durações diferentes e o span com erro no serviço C. O vídeo não menciona a propagação de contexto (`traceparent`) que costura os spans num único trace.

## Tracing como sintoma de escala (Uber)

Em [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]], o grafo de microsserviços da Uber em 2018 aparece numa visualização do [[wiki/entities/jaeger]]. O post diz que, sem as ferramentas certas, não há visibilidade de chamadas com muitas camadas de profundidade, e um pico de latência numa dependência distante gera cascata acima. Tracing ajuda a diagnosticar; a [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]] tenta reduzir o problema na estrutura.

## Key Sources

- [[wiki/sources/otel-sdk]] — OpenTelemetry: padrão unificado para traces, métricas e logs — vendor-agnostic. SDK TypeScript inicializa ANTES de qualquer import. Auto-instrumentation cobre HTTP, Express, Prisma, Redis...
- [[wiki/sources/distributed-tracing]]
- [[wiki/sources/observabilidade-ponta-a-ponta-opentelemetry-ia-amsterdam]] — arquitetura do Collector, instrumentação de libs de baixo nível, e correlação automática via IA/MCP
- [[wiki/sources/sre-capacidade-observabilidade-confiabilidade-custo]] — framing didático de tracing como a resposta natural a "tá muito lento" (fluxo/jornada/trace da chamada)
- [[wiki/sources/monitoramento-aplicacoes-ia-grafana-cloud-opentelemetry]] — PromQL como barreira de aprendizado ao explorar traces manualmente antes de recorrer ao assistente de IA
- [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]] — debug assíncrono como motivação (sem ferramenta específica)

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — tracing (OpenTelemetry, Jaeger, Zipkin) como ferramenta de diagnóstico de gargalo antes de reestruturar o sistema.
- [[wiki/sources/arquitetura-orientada-a-eventos-luiz-gago-faria-otavio-santana-eduardo-macris]] — rastrear origem/destino/falha de eventos é custo real de EDA; nem todo broker propaga trace sozinho ([[wiki/concepts/event-driven-architecture]])
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: demo de trace A→B→C com erro e latência simulados
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — grafo da Uber em 2018 no Jaeger; tracing como diagnóstico, DOMA como estrutura
