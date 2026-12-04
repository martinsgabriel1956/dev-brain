---
type: source
title: "Relembrando tipos de referência e primitivos (React: The Complete Guide, módulo 02, aula 09)"
aliases: ["Max React módulo 02 aula 09", "next-gen-javascript-09-refreshing-reference-and-primitive-types"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, tipos-primitivos, referencia, ponteiro, copia, spread, imutabilidade, react, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Relembrando tipos de referência e primitivos (React: The Complete Guide, módulo 02, aula 09)

## TL;DR

Aula de 4,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Não é JS novo, mas "super importante".

- **Primitivos** (números, strings, booleanos): `num2 = number` copia o valor ([[wiki/concepts/tipos-primitivos-javascript]]).
- **Referência** (objetos, arrays): a constante guarda "um ponteiro para aquele lugar na memória"; `secondPerson = person` copia o ponteiro. Mudar `person.name` para `'Manu'` muda o que `secondPerson` mostra ([[wiki/concepts/valor-e-referencia-javascript]]).
- **No React**, isso causa bugs: "manipular um objeto num lugar do app e, sem querer, manipular outro uso do mesmo objeto". A saída é copiar "de forma imutável": `const secondPerson = { ...person }` ([[wiki/concepts/spread-e-rest-javascript]]). Aí `secondPerson` continua com Max.

## Key Claims

- "Números, strings, booleanos: esses são os chamados tipos primitivos. Sempre que você reatribui ou guarda uma variável em outra variável, ela vai copiar o valor."
- "Objetos e arrays são tipos de referência."
- "Se você os reatribui, está copiando o ponteiro, não o valor."
- "Vamos aprender técnicas para copiar isso de forma imutável, o que significa que copiamos aquilo copiando de verdade o objeto, e não só um ponteiro."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/spread-e-rest-javascript]]
- [[wiki/concepts/shallow-compare]]

## Precisões e tensões com a wiki

- **A cópia com spread é rasa.** `{ ...person }` copia o primeiro nível; um `person.address` aninhado continua compartilhado. A aula chama de "cópia real" ([[wiki/concepts/valor-e-referencia-javascript]]); o PDF do módulo corrige com "(raso!)". Para cópia funda, `structuredClone` (2022) `[external]`. Confiança alta.
- **O motivo de verdade no React é a comparação, não só o efeito colateral.** O React decide re-renderizar comparando referências (`Object.is`): mutar o estado e passar o mesmo objeto para `setState` não dispara render, porque a referência não mudou ([[wiki/concepts/shallow-compare]], [[wiki/concepts/imutabilidade]]). A aula dá o motivo mais fraco (mexer em dois lugares). Confiança alta.
- **São sete primitivos**, não três: também `undefined`, `null`, `symbol` e `bigint` ([[wiki/concepts/tipos-primitivos-javascript]]). Confiança alta.
- **`const person` e `person.name = 'Manu'`:** a demo usa `const` e muda a propriedade sem erro, o que mostra que `const` trava a variável, não o objeto. A aula 02 deixou isso implícito ([[wiki/sources/react-the-complete-guide-modulo-02-02-let-e-const]]).
- **"Ponteiro" é modelo mental.** A linguagem não expõe ponteiros; a wiki registra o termo técnico *call by sharing* ([[wiki/concepts/valor-e-referencia-javascript]]). Concorda com o JavaScript Ninja, semana 12.

## Open Questions

- Nenhuma.

## Raw quotes

- "Isso vai se tornar importante no React, porque pode levar a comportamentos inesperados."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-10-funcoes-de-array]]
