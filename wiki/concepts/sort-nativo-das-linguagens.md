---
type: concept
title: "Sort Nativo das Linguagens"
aliases: ["sort nativo", "built-in sort", "Array.prototype.sort", "list.sort"]
date_created: 2026-09-29
date_updated: 2026-11-30
source_count: 2
tags: [cs-fundamentals, algoritmos, sorting, javascript, python, timsort, performance]
skill: cs-fundamentals
status: draft
---

# Sort Nativo das Linguagens

Funções como `.sort()` de JavaScript, Python e Java são algoritmos de ordenação já embalados. A tese da fonte: não tratá-las como caixa-preta — saber **qual algoritmo roda, qual sua complexidade e até que tamanho de entrada serve ao caso de uso**. A fonte levanta a pergunta mas não a responde.

## O que se sabe (fora da fonte)

- **JavaScript (V8, desde v7.0 / Chrome 70):** Timsort, "variante adaptativa e estável do Mergesort", O(n log n) no pior caso; antes usava Quicksort com Insertion Sort para arrays pequenos (instável, com pior caso O(n²)) [external] https://v8.dev/blog/array-sort.
- **Armadilha do JS:** sem função comparadora, os valores são convertidos com `toString()` e comparados lexicograficamente — ordenar números exige comparador (`(a, b) => a - b`) [external] mesma fonte.
- **Python:** Timsort (híbrido Merge + Insertion, estável, O(n) em dados quase ordenados); **Java:** `Arrays.sort` de objetos usa Timsort [skill: cs-fundamentals]. Para primitivos em Java o algoritmo é outro (não verificado aqui).

## Implicação prática

Para a maioria dos casos (até milhões de itens) o sort nativo já é O(n log n) e bem otimizado; "otimizar" costuma significar trocar a **chave/comparador** ou evitar ordenar (ex.: [[wiki/concepts/bucket-sort]], heap para top-k), não reescrever o algoritmo. Ver custo escondido em [[wiki/concepts/algoritmos-de-ordenacao]].

Relacionados: [[wiki/concepts/big-o]], [[wiki/concepts/algoritmos-de-busca]] (busca binária exige lista ordenada).

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] apresenta `array.sort()` como "ordem alfabética" e avisa que ele muda o array original. A armadilha de cima aparece verificada no Node 22: `[10, 9, 1, 100].sort()` dá `[1, 10, 100, 9]`, e `['banana', 'Zebra', 'água'].sort()` dá `['Zebra', 'banana', 'água']`. Com `localeCompare(b, 'pt-BR')`, o resultado é `['água', 'banana', 'Zebra']`. `[external]` O `sort` é estável desde o ES2019 (verificado), e `toSorted` (ES2023) ordena uma cópia.

## Key sources

- [[wiki/sources/ordenacao-selection-quicksort-bubble-sort-live-coding]] — pergunta de abertura: qual algoritmo está por trás de `.sort` e até onde é eficiente (resposta não fornecida pela fonte)
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: sort sem comparador não é alfabético; muta o array
