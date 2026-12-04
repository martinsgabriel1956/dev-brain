---
type: source
title: "Entendendo let e const (React: The Complete Guide, módulo 02, aula 02)"
aliases: ["Max React módulo 02 aula 02", "next-gen-javascript-02-understanding-let-and-const"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es6, let, const, var, escopo, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-02-let-e-const.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo let e const (React: The Complete Guide, módulo 02, aula 02)

## TL;DR

Aula de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Antes do ES6 o JS "só conhece `var`"; o ES6 trouxe `let` e `const` ([[wiki/concepts/var-let-const]]). Regra: `let` para o que muda, `const` para o que se atribui uma vez. No curso não aparece `var`, e "na maior parte das vezes é `const`".

Demo no [[wiki/entities/jsbin|JSBin]] (painéis JavaScript e Console, Ctrl+Enter): `myName = 'Max'`, depois `'Manu'`. Com `var` ou `let`, imprime os dois. Com `const`, imprime Max e lança erro na reatribuição: "uma chance de melhorar seu código".

## Key Claims

- "Let é, por assim dizer, o novo var: você o usa para valores variáveis."
- "Let e const também mudam algo por trás dos panos sobre o escopo das variáveis."
- "Use const se você planeja criar um valor constante, ou seja, algo que você só atribui uma vez e nunca muda. E esse é o caso com mais frequência do que você imagina."
- `const` "é simplesmente o mesmo que var, só que de um jeito mais moderno".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]] (criada neste ingest).
- Manu: colega dele, só nome de exemplo.

## Concepts

- [[wiki/concepts/var-let-const]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/hoisting-javascript]]

## Precisões e tensões com a wiki

- **"O mesmo que var" é falso.** A aula reduz a diferença a "algo sobre escopo". As diferenças que mudam código: escopo de bloco (`var` é de função), zona morta temporal (acessar antes da declaração lança `ReferenceError`, `var` dá `undefined`), sem redeclaração no mesmo escopo e, no topo de um script, não viram propriedade de `window` ([[wiki/concepts/var-let-const]], [[wiki/concepts/hoisting-javascript]]). O exemplo clássico é o laço com callback: `for (let i...)` cria um `i` por volta. Confiança alta.
- **`const` não torna o valor constante.** Trava a variável, não o objeto: `const person = {}` aceita `person.name = 'Manu'`. A própria aula 09 deste módulo faz isso sem comentar ([[wiki/concepts/valor-e-referencia-javascript]]). Confiança alta.
- **Concorda com a wiki:** "const por padrão, let quando reatribui" é a mesma regra do JavaScript Ninja e do FrontPUSH ([[wiki/concepts/var-let-const]]).
- O erro de reatribuição de `const` é um `TypeError` em tempo de execução ("Assignment to constant variable"), não de compilação `[external]`.

## Open Questions

- "Tecnicamente, porém, elas são... elas são todas só variáveis": repetição na fala, mantida.

## Raw quotes

- "Neste curso você nunca vai ver var."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-03-arrow-functions]]
