---
type: concept
title: "Operador typeof em JavaScript"
aliases: ["typeof", "operador typeof", "typeof null", "typeof operator", "checagem de tipo em tempo de execução", "type guard typeof"]
date_created: 2026-11-27
date_updated: 2026-12-03
source_count: 8
tags: [javascript, typeof, operador-unario, tipos-primitivos, validacao-de-argumentos]
skill: lang-dynamic
status: stub
---

# Operador typeof em JavaScript

Operador unário que devolve, como string, o tipo do operando. É confiável para primitivos e falho para objetos: tudo que não é função dá `'object'`, inclusive array e `null`. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof

| Operando | `typeof` |
|---|---|
| `undefined`, variável não declarada | `'undefined'` |
| `true` / `false` | `'boolean'` |
| `1`, `NaN`, `Infinity` | `'number'` |
| `'JS Ninja'` | `'string'` |
| `Symbol()` | `'symbol'` |
| `1n` | `'bigint'` |
| `function () {}`, `class {}` | `'function'` |
| `{}`, `[]`, `new String('a')`, **`null`** | `'object'` |

Todos verificados no Node 22.23.

## Armadilhas

- **`typeof null === 'object'`** é bug da primeira implementação (tag de tipo 0, o mesmo dos objetos). Uma proposta de corrigir no ES6 foi rejeitada por compatibilidade `[external]`. Para `null`, usar `x === null` ([[wiki/concepts/null-e-undefined]]).
- **`typeof NaN === 'number'`**: a guarda `typeof x === 'number'` deixa `NaN` passar. `Number.isFinite(x)` não deixa `[external]`.
- **Array e objeto** caem juntos em `'object'`: `Array.isArray(x)` ([[wiki/concepts/array]]); objeto não nulo, `x !== null && typeof x === 'object'`; tipo exato, `Object.prototype.toString.call(x)` ([[wiki/concepts/tipos-primitivos-javascript]]).
- **Zona morta temporal:** `typeof y` antes de `let y` dá `ReferenceError`, embora `typeof naoDeclarada` dê `'undefined'` ([[wiki/concepts/hoisting-javascript]]).

## Uso como guarda

```js
function subtract(num1, num2) {
  if (typeof num1 === 'number' && typeof num2 === 'number') {
    return num1 - num2
  }
  return 'Entre com dois números'
}
subtract(10, 2)    // 8
subtract('10', 2)  // 'Entre com dois números'
subtract(NaN, 1)   // NaN: passou na guarda
```

Em TypeScript, o mesmo `typeof` dentro de `if` é *type guard* e estreita o tipo no bloco `[external]`. Ver [[wiki/concepts/validacao-de-entrada]].

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]], a regra é "você pode confiar no typeof se você for utilizar ele para valores primitivos, de preferência número, string e Boolean". O bug do `null` é apresentado como "já documentado", com a previsão, que não se cumpriu, de que o ES6 o corrigiria. A guarda acima é a demo da aula (o texto exato da mensagem está ilegível na legenda).

## Relação com outros conceitos

- [[wiki/concepts/operadores-unarios-javascript]]: família do operador.
- [[wiki/concepts/wrapper-objects-javascript]]: `typeof new String('a')` dá `'object'`.
- [[wiki/concepts/sistema-de-tipos]]: checagem em tempo de execução de uma linguagem dinâmica.

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]], a aula volta ao `typeof`: serve para primitivos, mas array e objeto dão `'object'`, e a saída é `Array.isArray`. `[external]` `typeof null` também dá `'object'` (verificado); `Array.isArray` funciona entre realms, e `instanceof Array` não.

## No JavaScript Ninja, semana 17, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-1]], a regex aparece como "tipo primitivo". `[external]` `typeof /m/` dá `'object'` (verificado no Node 22). Para reconhecer uma regex: `valor instanceof RegExp` ou `Object.prototype.toString.call(valor) === '[object RegExp]'` ([[wiki/concepts/regex-expressao-regular]]).

## No JavaScript Ninja, semana 22, vídeos 01 e 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]], o `toString` de um objeto dá `[object Object]`, "um objeto do tipo objeto", com "um uso bem interessante daqui para frente": `Object.prototype.toString.call(x)` dá `[object Array]`, `[object Null]` (verificado), mais preciso que o `typeof`. Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]], o `null` "representa o objeto por causa de um bug".

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], o `typeof` é "somente para tipos primitivos [...] number, string, boolean"; array e objeto caem em `object`, e a aula usa [[wiki/concepts/object-prototype-tostring-javascript|Object.prototype.toString.call]]. `[external]` O `typeof` também separa `function`, `undefined`, `symbol` e `bigint`; e `Array.isArray` é o teste de array.

## No JavaScript Ninja, semana 33, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escrevendo-mais-testes]], o `sum` primeiro valida com `typeof num1 !== 'number'` e depois troca por `Object.prototype.toString.call`, porque `typeof new Number(9)` dá `'object'` ([[wiki/concepts/wrapper-objects-javascript]]). Precisão: no uso normal, `typeof x === 'number'` basta; nenhum dos dois rejeita `NaN` (`Number.isFinite` rejeita).

## Key sources

- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: tabela do typeof; typeof null; guarda em subtract
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: typeof de array é 'object'; Array.isArray resolve
- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: typeof de regex é 'object'
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: JavaScript Ninja, semana 22, vídeo 01: [object Object] e Object.prototype.toString
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: JavaScript Ninja, semana 22, vídeo 02: null como objeto por bug
- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: typeof no console da pausa para conferir que os valores são números
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: typeof só para primitivos; toString.call para objetos
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
