---
type: concept
title: "Thundering Herd"
aliases: ["thundering herd", "retry storm", "cache stampede"]
date_created: 2026-04-22
date_updated: 2026-11-30
source_count: 4
tags: [resiliencia, distribuidos, retry, cache, performance]
skill: tech-mentor-system-design
status: stable
---

# Thundering Herd

Fenômeno onde múltiplos clientes disparam requests simultâneos para o mesmo recurso, amplificando a carga no exato momento em que o sistema está mais vulnerável — geralmente durante recuperação de uma falha.

## Causas Comuns

- **Retry ingênuo:** todos os clientes falham ao mesmo tempo e retentam no mesmo instante
- **Cache stampede:** cache expira → todos os clientes tentam popular o cache simultaneamente → banco sobrecarregado
- **Backoff sem jitter:** intervalo fixo sincroniza clientes mesmo com delay

## Solução por Causa

| Causa | Solução |
|---|---|
| Retry simultâneo | [[wiki/concepts/retry-backoff]] — backoff exponencial + jitter |
| Cache stampede | Cache lock (apenas um reconstrói), probabilistic early expiration |
| Reconexão de WebSocket | Jitter no reconnect delay |

## Por que é Perigoso

O sistema em recuperação recebe carga máxima no pior momento — exatamente quando precisa de folga para estabilizar. Thundering herd pode transformar uma falha transitória de 10s em downtime de minutos.

## Key Sources

- [[wiki/sources/retry-backoff]]
- [[wiki/sources/conceitos-que-ninguem-ensina]]
- [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] — retry sem espera comparado a um DDoS contra o próprio sistema; jitter para as chamadas não coincidirem
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: pico de acessos na mesma página de produto como justificativa de cache por segundo
