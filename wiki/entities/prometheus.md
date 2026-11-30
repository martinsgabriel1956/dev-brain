---
type: entity
title: "Prometheus"
aliases: ["Prometheus"]
date_created: 2026-10-07
date_updated: 2026-11-30
source_count: 2
tags: [observabilidade, ferramenta]
skill: tech-mentor-system-design
status: stub
---

# Prometheus

Sistema de métricas (séries temporais); citado com Grafana para olhar CPU, memória, disco e rede ao procurar gargalo de infraestrutura. Ver [[wiki/concepts/observabilidade]], [[wiki/entities/grafana-labs]] e [[wiki/concepts/diagnostico-antes-de-reestruturar]].

## Backend de Métricas Atrás do OTel Collector

Na demo de [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]], o Prometheus recebe as métricas via [[wiki/concepts/opentelemetry-collector|Collector]] (e não por scraping direto dos apps) e mostra o `request total` por app no Grafana Explore (porta 9090).

## Key sources

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]]
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: backend de métricas alimentado pelo Collector
