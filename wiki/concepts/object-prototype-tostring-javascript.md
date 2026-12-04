---
type: concept
title: "Object.prototype.toString.call: o tipo real de um valor"
aliases: ["Object.prototype.toString.call", "toString.call", "[object Array]", "[object Arguments]", "Symbol.toStringTag", "isArray", "isFunction", "isObject", "checagem de tipo exata"]
date_created: 2026-12-02
date_updated: 2026-12-04
source_count: 4
tags: [javascript, tipos, typeof, object-prototype-tostring, call, type-checking, symbol-tostringtag, es5]
skill: lang-dynamic
status: stub
---

# Object.prototype.toString.call

O `toString` de `Object.prototype` devolve `"[object Tipo]"`. Chamado com `call` sobre qualquer valor ([[wiki/concepts/call-e-apply-javascript]]), ele dá um rótulo mais fino que o [[wiki/concepts/typeof-javascript|typeof]]. Os próprios tipos escondem esse método: `[1,2].toString()` dá `"1,2"`, porque `Array.prototype.toString` vem antes na cadeia ([[wiki/concepts/prototipos-javascript]]). Por isso se pega o de `Object.prototype` e se troca o `this`. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString

| Valor | `typeof` | `Object.prototype.toString.call` |
|---|---|---|
| `[1, 2]` | `object` | `[object Array]` |
| `{}` | `object` | `[object Object]` |
| `null` | `object` | `[object Null]` |
| `function(){}` | `function` | `[object Function]` |
| `arguments` | `object` | `[object Arguments]` |
| `new Date()` | `object` | `[object Date]` |
| `/x/` | `object` | `[object RegExp]` |
| `NaN` | `number` | `[object Number]` |

(verificado no Node 22)

```js
function is(tipo, valor) {
  return Object.prototype.toString.call(valor) === '[object ' + tipo + ']';
}
is('Array', [1, 2]); // true
```

## Limites

- **Forjável desde o ES2015.** `[external]` O rótulo vem de `Symbol.toStringTag` quando o objeto o define; uma classe com `get [Symbol.toStringTag]() { return 'Fake' }` dá `[object Fake]` (verificado). No ES5 vinha do `[[Class]]` interno e não dava para fingir ([[wiki/concepts/tipos-primitivos-javascript]]).
- **Há testes melhores para casos comuns.** `Array.isArray(x)` para array; `typeof x === 'function'` para função; `x !== null && typeof x === 'object'` para "é objeto". `Number.isFinite` para número válido, já que `NaN` também é `[object Number]`.
- **Não diz a classe do usuário.** `new Pessoa()` dá `[object Object]`; para isso, `instanceof` ou o `constructor`.

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], é "a maneira mais segura de você pegar um tipo de objeto [em] JavaScript": `typeof` "somente para tipos primitivos", e para o resto `Object.prototype.toString.call`, que mostra `[object Array]`, `[object Function]` e `[object Arguments]`. A aula monta `isArray`, `isFunction`, `isObject` e `isNumber` com essa comparação. Era o padrão de bibliotecas da época, como o Underscore; o `Symbol.toStringTag` tirou a garantia, e `Array.isArray` cobre o caso mais usado.

## No JavaScript Ninja, semana 31, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml]], `Object.prototype.toString.call(div)` mostra que a div é um elemento HTML (`[object HTMLDivElement]`, verificado no Chrome 156) e que o retorno do `innerHTML` é string.

## No JavaScript Ninja, semana 33, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escrevendo-mais-testes]], `isNumber(arg)` é `Object.prototype.toString.call(arg) === '[object Number]'`, que aceita primitivo e `new Number`. Também aceita `NaN` e `Infinity` (conferido). O `to.be.an('error')` do [[wiki/entities/chai|Chai]] usa a mesma ideia para checar `[object Error]`.

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]], o exemplo de `console.log` × `return` é uma função que compara `Object.prototype.toString.call(valor)` com `'[object Number]'` e só imprime o resultado.

## Key sources

- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: toString.call para o tipo real; funções is*
- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: tipo real de uma div e do innerHTML
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
- [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]]: JavaScript Ninja, aula bônus, vídeo 05: exemplo de função de checagem de tipo que só imprime
