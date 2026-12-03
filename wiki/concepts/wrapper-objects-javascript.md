---
type: concept
title: "Wrapper Objects em JavaScript (autoboxing)"
aliases: ["wrapper objects", "wrapper object", "objeto envoltório", "objetos wrapper", "autoboxing javascript", "new String", "new Number", "new Boolean", "primitive wrapper"]
date_created: 2026-11-27
date_updated: 2026-12-03
source_count: 6
tags: [javascript, wrapper-objects, autoboxing, tipos-primitivos, construtores, conversao-de-tipos]
skill: lang-dynamic
status: stub
---

# Wrapper Objects em JavaScript

Primitivos não são objetos e não têm propriedades. Mesmo assim, `'Daciuk'.length` dá 6 e `(26).toFixed(1)` funciona. Ao acessar uma propriedade num primitivo, o motor o embrulha num objeto do construtor correspondente (`String`, `Number`, `Boolean`, `Symbol`, `BigInt`), lê a propriedade, que vem do protótipo (`String.prototype` etc.), e descarta o embrulho. É o *autoboxing*. `[external]` https://developer.mozilla.org/en-US/docs/Glossary/Primitive

```js
var name = 'Daciuk'
name.length            // 6: wrapper String temporário
name.foo = 1
name.foo               // undefined: gravou no wrapper descartado ('use strict' dá TypeError)

var s = new String('Daciuk')
typeof s               // 'object'
s.valueOf()            // 'Daciuk', o primitivo de volta
s === 'Daciuk'         // false
s == 'Daciuk'          // true
!!new Boolean(false)   // true: todo objeto é truthy

null.length            // TypeError: null e undefined não têm wrapper
```

## Com new × sem new

| Forma | Resultado | Uso |
|---|---|---|
| `new String(x)`, `new Number(x)`, `new Boolean(x)` | Objeto wrapper (`typeof` dá `'object'`) | Quase nunca. ESLint `no-new-wrappers` proíbe `[external]` |
| `String(x)`, `Number(x)`, `Boolean(x)` | Primitivo convertido | Conversão explícita de tipo |
| `Symbol()`, `BigInt(1)` | Primitivo; `new` dá `TypeError` | Os wrappers existem (`Object(1n)`), mas só por autoboxing |

`Number(x)` equivale ao `+x` unário ([[wiki/concepts/operadores-unarios-javascript]]) e `Boolean(x)` equivale a `!!x` ([[wiki/concepts/truthy-e-falsy]]). Na conversão implícita de um wrapper, como em `new Number(30) + 1`, o motor chama `valueOf` (depois `toString`) via `ToPrimitive` `[external]`.

## Armadilhas

- Comparar wrapper com `===` falha ([[wiki/concepts/igualdade-javascript]]).
- `if (new Boolean(false))` entra no bloco.
- Dois `new String('a')` são objetos distintos: `new String('a') === new String('a')` dá `false`.
- Ver [[wiki/concepts/pitfalls-de-linguagem]].

## No JavaScript Ninja, semana 10, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-wrapper-objects]], a aula inteira é sobre o tema. O critério de objeto é ter "propriedades e métodos"; o paradoxo é `name.length` num primitivo; a resposta é o "objeto wrapper [...] um envoltório", criado para o acesso e descartado. Os construtores sem `new` "servem mais como conversores do que construtores". A aula cita três wrappers (os da era ES5); `Symbol` e `BigInt` ficaram de fora.

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]], verificado: `typeof new String('a')` dá `'object'`, enquanto `typeof 'a'` dá `'string'`. É mais um motivo para não criar wrappers com `new`: a guarda `typeof x === 'string'` recusa o wrapper.

## Relação com outros conceitos

- [[wiki/concepts/tipos-primitivos-javascript]]: quais valores são primitivos.
- [[wiki/concepts/objetos-javascript]]: protótipo, de onde os métodos vêm.
- [[wiki/concepts/string]]: o caso mais comum (`length`, `toUpperCase`).
- [[wiki/concepts/sistema-de-tipos]]: conversão implícita como tipagem fraca.

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], `new Object()` entra como a forma construtora de criar objeto, ao lado do literal, e "os objetos padrão de JavaScript" (String entre eles) herdam de `Object.prototype` ([[wiki/concepts/prototipos-javascript]]). `String.prototype`, que o autoboxing usa, é um elo dessa cadeia.

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], o wrapper reaparece para explicar o `length` do literal: "é como se ele criasse uma variável lá com new String('Fernando')", e o objeto "tem a propriedade". Todos os métodos de string funcionam pelo mesmo mecanismo ([[wiki/concepts/metodos-de-string-javascript]]).

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], o paralelo do construtor de regex é `new String('Fernando')`: "quando você cria com um construtor, você automaticamente cria um novo objeto", com o valor primitivo dentro. `[external]` Diferente de `String`, a regex não tem versão primitiva: literal e construtor dão o mesmo tipo de objeto.

## No JavaScript Ninja, semana 33, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escrevendo-mais-testes]], o `new Number` volta como motivo para validar tipo com `toString.call`: "ele já não é mais um número puro, ele é um objeto", mas "vai poder ser utilizado como um número" (`sum(new Number(1), new Number(9))` dá 10, conferido). A ingestão registra que proteger esse caso é pouco útil: ninguém cria número com `new Number` em código real.

## Key sources

- [[wiki/sources/javascript-ninja-wrapper-objects]]: JavaScript Ninja, semana 10, vídeo 01: wrapper como envoltório; new × sem new; valueOf
- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: typeof de wrapper é object
- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: new Object; construtores embutidos herdam de Object.prototype
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: new String explica length e métodos no literal
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: new String como paralelo do new RegExp
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
