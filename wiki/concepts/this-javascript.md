---
type: concept
title: "this (JavaScript)"
aliases: ["this", "palavra-chave this", "contexto de execução", "binding de this", "this binding", "valor de this"]
date_created: 2026-11-30
date_updated: 2026-12-01
source_count: 4
tags: [javascript, this, funcoes, metodos, objetos, modo-estrito]
skill: lang-dynamic
status: stub
---

# this (JavaScript)

Palavra-chave que, dentro de uma função comum, vale o objeto pelo qual a função foi **chamada**. O valor é decidido em cada chamada, não no lugar onde a função foi escrita. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this

## As regras, da mais forte para a mais fraca

| Forma de chamar | `this` vale |
|---|---|
| `new Construtor()` | o objeto novo ([[wiki/concepts/funcao-construtora-javascript]]) |
| `f.call(obj)`, `f.apply(obj)`, `f.bind(obj)()` | `obj` |
| `obj.metodo()` | `obj`, o que vem antes do ponto ([[wiki/concepts/objetos-javascript]]) |
| `f()` solta | `undefined` em modo estrito; o objeto global (`window`, `globalThis`) fora dele ([[wiki/concepts/window-e-bom]]) |

- **Arrow function** não tem `this` próprio: usa o do escopo onde foi escrita, e `call`/`bind` não o mudam ([[wiki/concepts/arrow-functions]]).
- **Listener de evento** (`el.addEventListener('click', function () {...})`): `this` é o elemento.
- **Topo do arquivo:** `window` num script clássico, `undefined` num módulo ES, `module.exports` num arquivo CommonJS do Node.

## Armadilhas

- **Método solto perde o `this`:** `var f = obj.metodo; f()` cai na regra da função solta. Acontece ao passar método como callback (`setTimeout(obj.metodo, 0)`). Remédio: `obj.metodo.bind(obj)` ou uma arrow function em volta.
- **Construtor sem `new`:** `this` vira o global e as propriedades vazam para ele ([[wiki/concepts/poluicao-do-escopo-global]]). Em modo estrito, dá `TypeError`.
- **Função interna dentro de método:** na era ES5, `function` dentro de um método tem o próprio `this` (global), daí o `var self = this`. Arrow functions resolvem.

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], o `this` "pode representar uma coisa diferente" conforme "o lugar onde ele está, ou [...] a forma como a gente for acessar ele". Três casos na aula: em `myObject.init()` é o objeto; em `myFunction()` é o `window`; num construtor com `new`, é "o objeto instanciado". O construtor sem `new` pendura as propriedades no `window`. `[external]` O "lugar onde ele está" não decide nada para funções comuns: só a chamada. Modo estrito, `call`/`apply`/`bind` e arrow functions não aparecem.

## arguments, o outro implícito (JavaScript Ninja, semana 15, vídeo 03)

Em [[wiki/sources/javascript-ninja-objeto-arguments]], o vídeo seguinte ao do `this` apresenta o outro valor que toda função comum recebe sem declarar: o `arguments`. `[external]` Os dois têm a mesma exceção: arrow functions não têm nenhum deles e usam os da função de fora ([[wiki/concepts/arguments-javascript]]).

## Modo estrito (JavaScript Ninja, semana 16, vídeo 01)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], o curso adota `'use strict'` em todo código dali em diante. `[external]` Com ele, o `this` de função solta deixa de ser o `window` da semana 15 e vira `undefined` (verificado no Node 22). O vídeo seguinte do curso, "global this === undefined", promete mostrar isso ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], o `this` de função solta é o `window` no modo normal e `undefined` no estrito: `this === undefined` dá `false` sem a diretiva e `true` com ela (verificado no Node 22). O curso liga isso ao construtor sem `new` da semana 15 ([[wiki/concepts/modo-estrito-javascript]]). `[external]` O que decide é a forma da chamada, não a função estar "no escopo global".

## Key sources

- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: this em método, em função solta (window) e em construtor; construtor sem new
- [[wiki/sources/javascript-ninja-objeto-arguments]]: JavaScript Ninja, semana 15, vídeo 03: arguments, o outro valor implícito de função
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: adoção do use strict, que muda o this de função solta
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: this solto undefined no modo estrito
