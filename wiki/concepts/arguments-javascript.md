---
type: concept
title: "arguments (JavaScript)"
aliases: ["arguments", "objeto arguments", "arguments object", "array-like", "objeto array-like", "rest parameter", "...args"]
date_created: 2026-11-30
date_updated: 2026-12-04
source_count: 8
tags: [javascript, funcoes, arguments, parametros, array-like, rest-parameter, es5]
skill: lang-dynamic
status: stub
---

# arguments (JavaScript)

Objeto que toda função comum (não arrow) recebe implicitamente, com todos os argumentos da chamada, declarados como parâmetro ou não. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments

```js
function soma() {
  var total = 0;
  for (var i = 0; i < arguments.length; i++) total += arguments[i];
  return total;
}
soma(1, 2, 3); // 6
```

## Array-like

Tem `length` e índices numéricos, mas não é array: `Array.isArray(arguments)` é `false` e não tem `map`, `forEach` etc. (verificado no Node 22). Para converter: `Array.prototype.slice.call(arguments)` (ES5) ou `Array.from(arguments)` / `[...arguments]` (ES2015) ([[wiki/concepts/metodos-de-array-javascript]]). `NodeList` e `HTMLCollection` do DOM são outros array-likes.

## Armadilhas

- **Ligação com os parâmetros:** fora do modo estrito, `arguments[0] = 99` muda o parâmetro `x` e vice-versa; em modo estrito, não (verificado).
- **Sombreamento:** um parâmetro ou variável chamado `arguments` esconde o objeto. Em modo estrito, é `SyntaxError` (verificado). Não é palavra reservada, mas é tratado como uma ([[wiki/concepts/identificadores-javascript]]).
- **Arrow function** não tem `arguments` próprio: enxerga o da função de fora ([[wiki/concepts/arrow-functions]]).
- **Performance:** em engines antigas, vazar `arguments` impedia otimizações; o rest parameter não tem esse problema.

## Hoje: rest parameter

`function soma(...nums) { return nums.reduce((a, b) => a + b, 0) }`. `nums` é um array de verdade, só com os argumentos que sobram depois dos parâmetros nomeados, e funciona em arrow functions ([[wiki/concepts/desestruturacao-javascript]]).

## No JavaScript Ninja, semana 15, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-arguments]], o `arguments` é "um objeto array-like [...] Ele funciona como array, mas ele não é um array", e "aparece implicitamente dentro de funções". `myFunction` sem parâmetros devolve todos os argumentos; `arguments[0]` e `arguments[1]` leem por índice. Aviso: "nunca nomeie o seu argumento aqui como arguments", porque ele "vai virar local" e esconde o objeto. `[external]` Fora do modo estrito isso não gera erro (a aula diz "acho que vai gerar um erro"); o rest parameter não aparece.

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], o curso adota `'use strict'` em toda IIFE. `[external]` A partir daí o "acho que vai gerar um erro" da semana 15 se confirma: parâmetro chamado `arguments` é `SyntaxError`, e `arguments[0] = 99` não muda mais o parâmetro ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], `console.log(arguments)` dentro da função passada ao `replace` mostra o que ela recebe: match inteiro, primeira captura, segunda captura. `[external]` Depois vêm a posição e a string inteira (`['de', 'd', 'e', 3, 'Conde de']`, verificado no Node 22). Numa arrow function não há `arguments`; use `(...args)` ([[wiki/concepts/grupo-de-captura-regex]]).

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], a HTMLCollection "funciona como array e como arguments": dá para percorrer com `for`, mas, como o `arguments`, "não tem método de array" ([[wiki/concepts/htmlcollection-e-nodelist]]).

## No JavaScript Ninja, semana 22, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], o `arguments` como exemplo de [[wiki/concepts/array-like-javascript|array-like]]: tem `length`, mas "arguments.forEach não é a função"; a saída é `Array.prototype.forEach.call(arguments, ...)` e `Array.prototype.reduce.call(arguments, ...)` ([[wiki/concepts/call-e-apply-javascript]]). `Array.from`, spread e rest ficam de fora (ES2015).

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], `Object.prototype.toString.call(arguments)` dentro da função dá `[object Arguments]`, e não `[object Array]` ([[wiki/concepts/object-prototype-tostring-javascript]]).

## Key sources

- [[wiki/sources/javascript-ninja-objeto-arguments]]: JavaScript Ninja, semana 15, vídeo 03: arguments implícito, array-like, acesso por índice, não nomear parâmetro como arguments
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict adotado; arguments como nome vira SyntaxError
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: arguments da função do replace
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: HTMLCollection comparada ao arguments
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: forEach e reduce emprestados para o arguments
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: arguments no painel Scope do depurador; reduce.call(arguments)
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: arguments é [object Arguments]

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]], o rest `(...args)` é apresentado como forma de receber "uma quantidade ilimitada de argumentos" já como array; `arguments` não é citado ([[wiki/concepts/spread-e-rest-javascript]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]
