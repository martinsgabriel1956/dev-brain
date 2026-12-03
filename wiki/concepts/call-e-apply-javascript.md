---
type: concept
title: "call e apply (JavaScript)"
aliases: ["call", "apply", "Function.prototype.call", "Function.prototype.apply", "fn.call", "fn.apply", "thisArg", "métodos emprestados", "method borrowing"]
date_created: 2026-12-02
date_updated: 2026-12-03
source_count: 6
tags: [javascript, funcoes, call, apply, this, array-like]
skill: lang-dynamic
status: stub
---

# call e apply

Dois métodos de `Function.prototype` que invocam a função escolhendo o `this` ([[wiki/concepts/this-javascript]]). Diferem só em como recebem os argumentos `[external]` ([MDN, call](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call), [MDN, apply](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply)):

```js
function m(a, b) { return [this.lastName, a, b] }
m.call({ lastName: 'Silva' }, 1, 2)    // ['Silva', 1, 2]: argumentos soltos
m.apply({ lastName: 'Silva' }, [1, 2]) // ['Silva', 1, 2]: um array (ou array-like)
m.apply(null, { length: 2, 0: 'x', 1: 'y' }).slice(1) // ['x', 'y']
```

Verificado no Node 22.23.

## Usos

- **Fixar o `this`** de uma função que não é método do objeto.
- **Emprestar métodos** de `Array.prototype` para [[wiki/concepts/array-like-javascript|array-likes]]: `Array.prototype.forEach.call(arguments, fn)`.
- **Checar tipo:** `Object.prototype.toString.call(x)` dá `[object Array]`, `[object Null]`... ([[wiki/concepts/typeof-javascript]]).
- **Espalhar um array como argumentos** com `apply`: `Math.max.apply(null, nums)`. Hoje, spread: `Math.max(...nums)`.

## Armadilhas

- **`null`/`undefined` como `this`:** viram o objeto global fora do modo estrito; no estrito ficam como estão (verificado). Primitivos são embrulhados fora do estrito ([[wiki/concepts/modo-estrito-javascript]], [[wiki/concepts/wrapper-objects-javascript]]).
- **Arrow function ignora** o `this` passado: herda o do escopo ([[wiki/concepts/arrow-functions]]).
- **`bind`** (ES5) é o irmão que não invoca: devolve uma função nova com o `this` fixo, útil em callbacks `[external]`.
- `apply` com array enorme pode passar do limite de argumentos do motor.

## No JavaScript Ninja, semana 22 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]], "a tradução de call significa chamar": `fn.call()` é `fn()`, e o primeiro argumento "é o this daquela função" (`myFunction.call(obj)` mostra `Daciuk`, `call(obj2)` mostra `Silva`). Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]], os argumentos seguintes vão para os parâmetros; `null` quando não se quer `this` (a aula diz que aí "a própria função" vira o `this`, o que é falso); e o `apply`, para quando os argumentos vêm num array: "você só passa dois". Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], o uso prometido: `Array.prototype.forEach.call(arguments, ...)` e `reduce.call`, "pra enganar, entre aspas, o JavaScript".

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], dois usos de método emprestado: `Array.prototype.slice.call(divs)` e `Object.prototype.toString.call(x)`, "usar o call para passar quem é o this" ([[wiki/concepts/object-prototype-tostring-javascript]]).

## No JavaScript Ninja, semana 31, vídeo 06 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-math]], o uso clássico do `apply`: `Math.max.apply(Math, numbers)`, porque o `apply` "aceita o array como segundo parâmetro". Desde o ES2015, `Math.max(...numbers)` ([[wiki/concepts/objeto-math-javascript]]).

## Key sources

- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: JavaScript Ninja, semana 22, vídeo 01: call invoca e define o this
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: JavaScript Ninja, semana 22, vídeo 02: argumentos no call, null como this, apply com array
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: métodos de Array.prototype emprestados com call/apply
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: Array.prototype.reduce.call(arguments) como exemplo de debug
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: slice.call e toString.call
- [[wiki/sources/javascript-ninja-objeto-math]]: JavaScript Ninja, semana 31, vídeo 06: Math.max.apply com array
