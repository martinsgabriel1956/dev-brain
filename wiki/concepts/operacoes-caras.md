---
type: concept
title: "Operações Caras (Consciência de Desempenho)"
aliases: ["operações fundamentalmente custosas", "expensive operations", "latency numbers every programmer should know", "números de latência", "naturalmente eficiente", "morte por mil cortes"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [desempenho, performance, latencia, ousterhout, cs-fundamentals, rede, io, memoria, cache-miss]
skill: tech-mentor-backend
status: draft
---

# Operações Caras (Consciência de Desempenho)

O caminho do meio de [[wiki/entities/john-ousterhout]] entre otimizar cada instrução e ignorar desempenho (20.1, [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]): saber quais operações são fundamentalmente caras e, quando a alternativa barata é tão simples quanto a cara, escolher a barata. O resultado é código "naturalmente eficiente" sem complexidade a mais.

## Por que não ignorar desempenho

Ineficiências pequenas espalhadas pelo código podem deixar o sistema 5 a 10 vezes mais lento do que precisaria (estimativa do autor). Nessa "morte por mil cortes" não há gargalo único: nenhuma correção isolada tem grande impacto, e o profiler não aponta um culpado. É a mesma forma de [[wiki/concepts/complexidade-incremental]].

## A lista do livro

| Operação | Custo citado | Em instruções |
|---|---|---|
| Ida e volta na rede do data center | 10–50 µs | dezenas de milhares |
| Ida e volta em rede de longa distância | 10–100 ms | |
| E/S em disco | 5–10 ms | milhões |
| E/S em flash ([[wiki/concepts/memoria-flash]]) | 10–100 µs | |
| Memória não volátil nova | ~1 µs | ~2.000 |
| Alocação dinâmica (`malloc`, `new`) | alocação, liberação e GC ([[wiki/concepts/gerenciamento-de-memoria]]) | |
| *Cache miss* (DRAM → cache do processador) | | algumas centenas |

Em muitos programas, o desempenho é determinado tanto pelos *cache misses* quanto pela computação. Os números envelhecem; as ordens de grandeza entre as linhas mudam bem mais devagar.

`[external]` A mesma ideia circula como *Latency Numbers Every Programmer Should Know*, tabela popularizada por Jeff Dean e Peter Norvig (de memória, sem fetch).

## Escolhas naturalmente eficientes

- **Tabela hash × mapa ordenado:** igualmente simples de usar; use a tabela hash ([[wiki/concepts/hashmap]]) a menos que precise da ordenação. O livro fala em 5–10× mais rápida, sem dado; para coleções pequenas a diferença pode sumir ([[wiki/concepts/big-o]]).
- **Array de structs × array de ponteiros (C/C++):** uma alocação grande em vez de uma por elemento. `[external]` O layout contíguo também poupa um *cache miss* por elemento ao percorrer o array.
- **Classes profundas × rasas:** mais trabalho por chamada, menos travessias de camada ([[wiki/concepts/modulo-profundo]]).
- **Menos casos especiais:** código que não precisa existir não roda ([[wiki/concepts/eliminar-casos-especiais]]).

## Quando aceitar complexidade

- Pequena e escondida atrás da interface: pode valer, lembrando que ela se acumula.
- Grande, ou vazando para interfaces: comece simples e otimize depois, se virar problema.
- Com evidência clara de que o desempenho vai importar: implemente a versão rápida já. Exemplo: o *kernel bypass* do [[wiki/entities/ramcloud]], decidido por medições anteriores ([[wiki/concepts/kernel]]).

## Como aprender os custos

Com [[wiki/concepts/microbenchmark|microbenchmarks]], não com intuição: a 20.2 diz que a intuição sobre desempenho não é confiável, mesmo a de desenvolvedores experientes.

## Relação com outros conceitos

- [[wiki/concepts/otimizacao-prematura]]: escolher a estrutura certa de início não é otimização prematura; a própria página lista algoritmo e estrutura de dados entre os casos legítimos.
- [[wiki/concepts/projetar-em-torno-do-caminho-critico]]: o remédio quando a prevenção não bastou.
- [[wiki/concepts/cache]]: a hierarquia de velocidade é a mesma lista vista do lado de quem guarda cópias.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: 20.1, a lista, os exemplos e o critério de complexidade
