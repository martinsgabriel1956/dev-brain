---
type: source
title: "Relembrando funções de array (React: The Complete Guide, módulo 02, aula 10)"
aliases: ["Max React módulo 02 aula 10", "next-gen-javascript-10-refreshing-array-functions"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, array, map, filter, sort, callback, mdn, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-10-funcoes-de-array.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Relembrando funções de array (React: The Complete Guide, módulo 02, aula 10)

## TL;DR

Aula de 2,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). [[wiki/concepts/metodos-de-array-javascript|Métodos de array]] (`filter`, `sort`, `map`...) recebem uma função e a executam em cada elemento; o que ela deve devolver depende do método (consulte o [[wiki/entities/mdn-web-docs|MDN]]). Demo no [[wiki/entities/jsbin|JSBin]]: `numbers.map(num => num * 2)` dá `[2, 4, 6]`, e "map sempre retorna um array novo"; `numbers` fica inalterado. Não são JS de próxima geração, "mas JavaScript normal".

## Key Claims

- "Todos esses métodos funcionam do mesmo jeito, porém: eles recebem uma função como entrada, e esta função [...] é então simplesmente executada em cada elemento do array."
- "O que você tem que fazer nesta função interna depende de qual função de array você está usando."
- "Convenientemente map sempre retorna um array novo, então um array novo de verdade."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]], [[wiki/entities/mdn-web-docs]].

## Concepts

- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/funcoes-de-primeira-classe]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/arrow-functions]]

## Precisões e tensões com a wiki

- **`sort` não funciona "do mesmo jeito": muta o original.** `map` e `filter` devolvem array novo; `sort` (e `reverse`, `splice`) reordena o próprio array e devolve ele mesmo (verificado no Node 22: `a.sort() === a`). No estado React, isso é o bug da aula 09. A versão sem mutação é `toSorted` (ES2023) ou `[...arr].sort()` ([[wiki/concepts/metodos-de-array-javascript]]). A aula lista `sort` ao lado de `map` sem avisar. Confiança alta.
- **`sort` sem comparador ordena como string:** `[10, 9, 1].sort()` dá `[1, 10, 9]`; para números, `(a, b) => a - b` `[external]`.
- **Não são "next-gen", certo:** `map`, `filter` e `forEach` são do ES5 (2009) ([[wiki/concepts/ecmascript]]).
- **No React**, `map` é o jeito de renderizar listas, com `key` em cada item ([[wiki/concepts/metodos-de-array-javascript]], seção "No React"). A aula prepara isso sem dizer.

## Open Questions

- Nenhuma.

## Raw quotes

- "Esteja preparado para encontrá-las."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]
