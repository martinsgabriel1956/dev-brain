---
type: concept
title: "this (JavaScript)"
aliases: ["this", "palavra-chave this", "contexto de execução", "binding de this", "this binding", "valor de this"]
date_created: 2026-11-30
date_updated: 2026-12-04
source_count: 13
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

## call, apply e o thisArg (JavaScript Ninja, semana 22)

Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]] e [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]], o `this` explícito: `fn.call(obj, ...)` e `fn.apply(obj, [...])` ([[wiki/concepts/call-e-apply-javascript]]). A aula diz que, com `null`, "a própria função" vira o `this`; `[external]` fora do modo estrito vira o objeto global, e no estrito fica `null` (verificado). Em [[wiki/sources/javascript-ninja-prototype]], o `this` de um método posto em `MyFunction.prototype` é a instância que o chamou. Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], o segundo argumento do `forEach`/`map`/`filter` define o `this` do callback (ignorado por arrow function).

## No JavaScript Ninja, semana 25, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]], "o this, dentro da função de callback do evento, ele representa o próprio elemento": `this.value` lê o input e o select. Vale para `function`; numa arrow function, `this` é o de fora, e `event.currentTarget` serve nos dois casos.

## Key sources

- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: this em método, em função solta (window) e em construtor; construtor sem new
- [[wiki/sources/javascript-ninja-objeto-arguments]]: JavaScript Ninja, semana 15, vídeo 03: arguments, o outro valor implícito de função
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: adoção do use strict, que muda o this de função solta
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: this solto undefined no modo estrito
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: JavaScript Ninja, semana 22, vídeo 01: call define o this
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: JavaScript Ninja, semana 22, vídeo 02: null como this (a aula erra o resultado)
- [[wiki/sources/javascript-ninja-prototype]]: JavaScript Ninja, semana 22, vídeo 03: this no método do prototype é a instância
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: thisArg do forEach
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: this.value no callback de input e change

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-03-arrow-functions]], `this` numa arrow "sempre mantém seu contexto e não o muda de forma surpreendente em tempo de execução". `[external]` Mais preciso: a arrow não tem `this`, herda o do escopo de criação, e `call`/`bind` não o mudam. Na aula 06 ([[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]), o método como campo-arrow numa classe captura a instância: era a solução para `onClick={this.handleClick}` em componentes de classe, antes feita com `bind` no constructor ([[wiki/concepts/classes-javascript]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-03-arrow-functions]]
- [[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

`onClick={this.switchNameHandler}` só funciona porque o handler é campo-arrow; com método comum, o `this` se perde quando o React chama a função solta ([[wiki/sources/react-the-complete-guide-modulo-03-14-tratando-eventos]]). `bind(this, 'Max!')` fixa o `this` e pré-preenche argumentos ([[wiki/sources/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-14-tratando-eventos]]
- [[wiki/sources/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos]]
