---
type: concept
title: "Blast Radius"
aliases: ["raio de explosão", "failure blast radius"]
date_created: 2026-04-22
date_updated: 2026-12-09
source_count: 4
tags: [resiliencia, blast-radius, system-design, isolamento]
skill: tech-mentor-system-design
status: stub
---

# Blast Radius

Extensão do impacto quando um componente falha. Quanto menor o blast radius, mais contida a falha.

## Sem Isolamento

```
Pool compartilhado de 100 threads:
Serviço B (lento): usa 10 → 20 → 50 → 80 → 100 threads
Serviço C (normal): quer 10 threads → não tem → falha
Serviço D (crítico): quer 5 threads → não tem → falha
→ blast radius: 1 serviço lento derrubou 3
```

## Como Reduzir

- [[wiki/concepts/bulkhead]] — pools separados por downstream
- [[wiki/concepts/circuit-breaker]] — corta falhas antes de cascatear
- Filas assíncronas — desacopla produtor de consumidor

## Blast radius como critério de camada (Uber)

No layer design da [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]], a camada de um domínio é definida pelo raio de impacto: embaixo (infraestrutura, negócio) ficam domínios genéricos com muitos dependentes e blast radius grande; em cima (apresentação, edge), os específicos de um app, com blast radius pequeno. Cada camada só depende das de baixo ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]).

## Key Sources

- [[wiki/sources/cell-based-architecture]] — Cell-Based Architecture particiona o sistema em células funcionalmente completas e independentes — cada célula serve um subconjunto de usuários ou tenants. Falha em uma célula não afeta as demais...
- [[wiki/sources/bulkhead]]
- [[wiki/sources/seguranca-rede-wifi-pequeno-comercio-mikrotik-isolamento-clientes]] — Rede plana = raio total: um dispositivo de visitante comprometido enxerga tudo ([[wiki/concepts/rede-plana]]); separar APs também isola a falha de capacidade ([[wiki/concepts/degradacao-de-ap-por-numero-de-conexoes]]).
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — camadas da DOMA ordenadas por blast radius
