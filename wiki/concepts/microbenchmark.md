---
type: concept
title: "Microbenchmark"
aliases: ["microbenchmarks", "micro-benchmark", "framework de microbenchmarks", "medir uma operação isolada"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [desempenho, performance, benchmark, medicao, ousterhout]
skill: tech-mentor-backend
status: stub
---

# Microbenchmark

Pequeno programa que mede o custo de uma única operação, isolada. Para [[wiki/entities/john-ousterhout]], é a melhor maneira de aprender o que é caro e o que é barato ([[wiki/concepts/operacoes-caras]]), em vez de confiar na intuição (20.1, [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]).

## O caso do RAMCloud

No [[wiki/entities/ramcloud]], um framework simples de microbenchmarks levou alguns dias para ser criado. Depois, um novo microbenchmark levava 5 a 10 minutos; o projeto acumulou dezenas. Serviram para entender bibliotecas existentes e medir classes novas. Os números da classe `Buffer` (8,8 → 4,75 ns para anexar 1 byte) são desse tipo de medição ([[wiki/concepts/projetar-em-torno-do-caminho-critico]]).

## Regras para não medir errado

`[skill: tech-mentor-backend]` `references/performance-benchmarking.md`:

- Aquecer antes de medir (JIT, caches do SO, *pools*).
- Mudar uma variável por vez.
- Repetir várias vezes para tirar ruído e *outliers*.
- Ambiente parecido com o de produção.
- Ferramentas por linguagem: `tinybench` (Node.js), `go test -bench` com `-benchmem`, JMH (Java).

## Limites

- Mede a operação, não o sistema. Para achar onde o sistema gasta tempo é preciso medir a fundo o sistema real, como pede a 20.2: [[wiki/concepts/cpu-profiling]] e [[wiki/concepts/flame-graph]].
- Fora do contexto real, compilador e JIT podem eliminar código cujo resultado não é usado, e o número sai bom demais `[external]`.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: 20.1, o framework do RAMCloud
