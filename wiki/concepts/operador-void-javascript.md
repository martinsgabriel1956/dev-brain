---
type: concept
title: "Operador void (JavaScript) e javascript:void(0)"
aliases: ["void", "void 0", "void(0)", "javascript:void(0)", "javascript: URL", "URL javascript:"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
tags: [javascript, operador, void, undefined, javascript-url, html]
skill: lang-dynamic
status: stub
---

# Operador void (JavaScript)

`void expressão` avalia a expressão e devolve sempre `undefined`. É operador unário, como `typeof` e `delete`, não função: `void(0)` e `void 0` são a mesma coisa, o parêntese só agrupa ([[wiki/concepts/typeof-javascript]]).

## Onde aparece

- **`href="javascript:void(0)"`**: o link que "não faz nada". Numa URL `javascript:`, o navegador roda o código e, **se o resultado não for `undefined`, substitui o documento por ele**. Verificado no Chrome 156: `javascript:'oi'` trocou a página pela palavra "oi"; `javascript:void 0` não mudou nada. O `void` garante o `undefined` `[external]` (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void).
- **`undefined` seguro em código antigo**: antes do ES5, `undefined` era uma global reatribuível, e `void 0` era a forma garantida de obtê-lo. Minificadores ainda trocam `undefined` por `void 0` (é mais curto).
- **Arrow function sem retorno**: `() => void fazAlgo()` descarta o valor de propósito.

## Não confundir com o void de tipo

Em C, Java e [[wiki/entities/typescript|TypeScript]], `void` é **tipo de retorno**: a função não devolve valor útil. Isso é tipagem estática ([[wiki/concepts/sistema-de-tipos]]). O `void` de JavaScript é outra coisa, um operador de expressão. As duas ideias só têm o nome em comum.

## Alternativa

Para um elemento clicável que não navega, `<button type="button">` com listener; num link que precisa de `href`, `event.preventDefault()` no listener ([[wiki/concepts/event-listener-javascript]], [[wiki/concepts/eventos-inline-html]]).

## No JavaScript Ninja, semana 25, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], `void` é "uma palavra reservada [...] que na verdade ele significa nada": `void 0`, `void 1`, "void de qualquer coisa, não vai retornar nada". "O void não é uma função"; o parêntese "é só para delimitar". A aula compara com o `void` de retorno das linguagens "fortemente tipadas"; o eixo certo é estática × dinâmica.

## Key sources

- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: javascript:void(0), void não é função
