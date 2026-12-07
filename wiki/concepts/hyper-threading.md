---
type: concept
title: "Hyper-threading (SMT)"
aliases: ["hyper-threading", "hyperthreading", "SMT", "simultaneous multithreading", "processador lógico", "núcleo lógico"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 1
tags: [hardware, cpu, cs-fundamentals, paralelismo]
skill: cs-fundamentals
status: stub
---

# Hyper-threading (SMT)

Nome comercial da Intel para *simultaneous multithreading*: cada núcleo físico se apresenta ao [[wiki/concepts/sistema-operacional]] como dois núcleos lógicos. Assim ele aproveita o tempo em que um programa está parado ou lento para executar outro ([[wiki/sources/cs50-understanding-technology-hardware]]).

## Lógico não é físico

Na máquina Windows da aula: 1 soquete, 2 núcleos físicos, 4 processadores lógicos. Malan diz que, graças a isso, o computador "acha que tem mais poder computacional do que realmente tem", e essa é a ressalva certa. As duas threads lógicas dividem as mesmas unidades de execução e o mesmo cache do núcleo. O ganho vem de preencher bolhas, como a espera por memória ([[wiki/concepts/hierarquia-de-memoria]]), e fica bem abaixo de 2× (inferência da wiki).

O System Profiler do Mac mostrado na aula nem menciona hyper-threading; o Windows detalha mais.

## Relações

- [[wiki/concepts/multicore]]: núcleos físicos de verdade.
- [[wiki/concepts/thread]]: a abstração de software que o SO agenda nesses núcleos lógicos.
- [[wiki/concepts/cpu]]

## Key sources

- [[wiki/sources/cs50-understanding-technology-hardware]]
