---
type: source
title: "Usando os operadores spread e rest (React: The Complete Guide, módulo 02, aula 07)"
aliases: ["Max React módulo 02 aula 07", "next-gen-javascript-07-using-spread-and-rest-operators"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es6, spread, rest, rest-parameters, filter, imutabilidade, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Usando os operadores spread e rest (React: The Complete Guide, módulo 02, aula 07)

## TL;DR

Aula de 6,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). "É só um operador: três pontos"; o nome depende de onde se usa ([[wiki/concepts/spread-e-rest-javascript]]).

- **Spread** separa elementos de array ou propriedades de objeto: `[...oldArray, 1, 2]`, `{...oldObject, newProp: 5}`. Se o antigo já tinha `newProp`, "nossa própria propriedade tem precedência".
- **Rest** junta argumentos num array, na lista de parâmetros: `function sortArgs(...args)`.

Demo no [[wiki/entities/jsbin|JSBin]]:

```js
const numbers = [1, 2, 3]
const newNumbers = [...numbers, 4]      // [1, 2, 3, 4]; sem os pontos, o array viraria um elemento
const person = { name: 'Max' }
const newPerson = { ...person, age: 28 } // { name: 'Max', age: 28 }
const filter = (...args) => args.filter(el => el === 1)
filter(1, 2, 3)                          // [1]
```

Spread é o uso que mais aparece no curso, para copiar arrays e objetos "com segurança"; rest, "com menos frequência". Explica de passagem `===` (tipo e valor) e `filter`.

## Key Claims

- "Na verdade, é só um operador: três pontos [...] se o chamamos de spread ou rest depende de onde o usamos."
- "Se o objeto antigo também tivesse uma propriedade newProp, ela seria sobrescrita pela nossa newProp 5 aqui. Então nossa própria propriedade tem precedência."
- O rest "é usado para juntar uma lista de argumentos de função num array", e então "podemos aplicar métodos de array".
- Spread serve para "copiar arrays convenientemente ou adicionar propriedades a um objeto enquanto copia com segurança aquele objeto antigo".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]].

## Concepts

- [[wiki/concepts/spread-e-rest-javascript]] (criada neste ingest)
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/igualdade-javascript]]

## Precisões e tensões com a wiki

- **A precedência depende da ordem, não de ser "nossa".** Vence a última propriedade escrita: `{...o, newProp: 5}` dá 5, `{newProp: 5, ...o}` dá o valor de `o` (verificado no Node 22). A aula está certa para a ordem do slide. Confiança alta.
- **"Operador" é força de expressão.** A especificação e o MDN chamam de *spread syntax* e *rest parameters*/*rest elements*: não é operador (não produz um valor sozinho; `...x` solto é erro de sintaxe) `[external]`. E rest não é só em parâmetros: também na desestruturação (`const [first, ...others] = arr`), o uso mais comum hoje ([[wiki/concepts/desestruturacao-javascript]]). Confiança alta.
- **"Recursos do futuro":** spread e rest em arrays e parâmetros são ES2015; em objetos, ES2018. O erro do JSBin no spread de objeto era isso ([[wiki/concepts/ecmascript]]). Confiança alta.
- **"Copiar com segurança" é cópia rasa.** Objetos aninhados continuam compartilhados; para estado React aninhado, espalhar em cada nível ou `structuredClone` ([[wiki/concepts/valor-e-referencia-javascript]]). O PDF do módulo diz "(raso!)"; a aula não ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]). Confiança alta.
- **Rest × `arguments`:** rest é array de verdade e funciona em arrow; `arguments` é array-like e não existe em arrow ([[wiki/concepts/arguments-javascript]]). Concorda com o JavaScript Ninja, semana 15.

## Open Questions

- "Na verdade não adicionamos o array antigo": a legenda diz "we don't add the old element", lido pelo contexto como array.

## Raw quotes

- "Sim, isso pode parecer estranho, mas o operador é só três pontos."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-08-desestruturacao]]
