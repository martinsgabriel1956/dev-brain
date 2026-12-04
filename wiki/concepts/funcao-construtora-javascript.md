---
type: concept
title: "Função construtora e operador new (JavaScript)"
aliases: ["função construtora", "construtor", "constructor function", "operador new", "new", "palavra-chave new", "new Object"]
date_created: 2026-11-30
date_updated: 2026-12-04
source_count: 7
tags: [javascript, funcoes, objetos, new, this, prototipo, es5]
skill: lang-dynamic
status: stub
---

# Função construtora e operador new (JavaScript)

Função comum chamada com `new` para criar objetos do mesmo formato. Por convenção, o nome começa com maiúscula (`Pessoa`), o que só sinaliza que ela deve ser chamada com `new`; a linguagem não exige. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new

```js
function Pessoa(nome) {
  this.nome = nome;
}
Pessoa.prototype.ola = function () { return 'olá, ' + this.nome; };

var p = new Pessoa('Ana');   // { nome: 'Ana' }, herda ola()
```

## O que o new faz

1. Cria um objeto vazio cujo protótipo é `Pessoa.prototype` ([[wiki/concepts/prototipos-javascript]]).
2. Chama a função com `this` apontando para esse objeto ([[wiki/concepts/this-javascript]]).
3. Devolve o objeto, a não ser que a função retorne **outro objeto**, que então substitui a instância. Retornar primitivo é ignorado (verificado no Node 22).

Cada `new` cria um objeto distinto: `new Object() === new Object()` é `false`, como `{} === {}` ([[wiki/concepts/valor-e-referencia-javascript]]).

## Construtores embutidos

`Object`, `Array`, `String`, `Number`, `Date`, `RegExp` e outros ficam no objeto global. Para os primitivos, `new String('a')` cria um wrapper (objeto), enquanto `String(1)` sem `new` converte ([[wiki/concepts/wrapper-objects-javascript]]). Para `Object` e `Array`, o literal (`{}`, `[]`) é o preferido.

## Chamada sem new

Sem `new`, é uma função comum: devolve `undefined` (ou o que retornar), e `this` é o objeto global fora do modo estrito. As atribuições `this.x = ...` viram globais ([[wiki/concepts/poluicao-do-escopo-global]]). Em modo estrito, `this` é `undefined` e a atribuição lança `TypeError`. Defesas: `'use strict'`; na era ES5, `if (!(this instanceof Pessoa)) return new Pessoa(nome)`; desde o ES2015, `class`, que lança `TypeError` se chamada sem `new`.

## Alternativas

- `class Pessoa { constructor(nome) { this.nome = nome } }`: açúcar sobre a mesma mecânica de protótipo, com modo estrito e `new` obrigatório ([[wiki/concepts/programacao-orientada-a-objetos]]).
- Função fábrica que retorna um literal, sem `new` nem `this` ([[wiki/concepts/factory-pattern]]).
- `Object.create(proto)` para escolher o protótipo direto.

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], `new Object()` "é na verdade um objeto vazio", e dois deles comparados dão `false`. O construtor próprio atribui `this.prop1` e `this.prop2`, com "a primeira letra maiúscula" por convenção, e é chamado com `new`: "o this vai apontar para o que tiver em construção". Sem `new`, retorna `undefined` e pendura `prop1` e `prop2` no `window`. `[external]` A aula diz que um `return` de qualquer coisa seria devolvido; com `new`, só um objeto retornado substitui a instância. `prototype`, modo estrito e `class` não aparecem.

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], o curso adota `'use strict'`. `[external]` Com ele, o construtor chamado sem `new` da semana 15 para de vazar para o `window`: `this` é `undefined` e `this.p = 1` lança `TypeError: Cannot set properties of undefined` (verificado no Node 22) ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], o `Person(name, lastName, age)` do desafio 15: com `new`, objeto novo; sem `new`, "a mesma coisa que eu utilizar window.name, window.lastName, window.age". Com `'use strict'`, a primeira atribuição falha porque `this` é `undefined`. `[external]` É `TypeError: Cannot set properties of undefined (setting 'name')` no Chrome atual; `class` já lança sem `new` mesmo sem a diretiva ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], `RegExp` "funciona mais ou menos exatamente como os outros construtores": `new RegExp('nando')` equivale ao literal `/nando/`, como `new Object()` a `{}`; o literal é "uma forma mais rápida". `[external]` `RegExp('a', 'g')` sem `new` também cria a regex (verificado no Node 22).

## No JavaScript Ninja, semana 22, vídeos 01 e 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]], revisão: "quando você usa o new, você cria um novo objeto, que é aquele this". Em [[wiki/sources/javascript-ninja-prototype]], enfim o `prototype` do construtor: `this.name`/`this.lastName` no corpo e `MyFunction.prototype.fullName` fora dele; a instância herda o método, e o que se adiciona ao protótipo depois do `new` aparece nas instâncias antigas (verificado). Propriedade própria do construtor vence a do protótipo, mas não é proteção: dá para reatribuir na instância. `[external]` Método no protótipo existe uma vez; no construtor, uma cópia por instância.

## Key sources

- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: new Object, construtor próprio com this.prop1/prop2, construtor sem new vaza para o window
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict faz o construtor sem new lançar TypeError
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: Person sem new vaza para window; com use strict lança TypeError
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: RegExp como construtor nativo
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: JavaScript Ninja, semana 22, vídeo 01: new cria o objeto que é o this
- [[wiki/sources/javascript-ninja-prototype]]: JavaScript Ninja, semana 22, vídeo 03: métodos em Construtor.prototype; protótipo vivo

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]], classes são "uma forma mais conveniente de criar funções construtoras". `[external]` Quase: além da sintaxe, classe exige `new`, não é içada utilizável e roda em modo estrito ([[wiki/concepts/classes-javascript]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]]
