---
type: concept
title: "Getter e setter (JavaScript)"
aliases: ["getter", "setter", "get e set", "propriedade de acesso", "accessor property", "Object.defineProperty get set"]
date_created: 2026-12-01
date_updated: 2026-12-03
source_count: 4
tags: [javascript, objetos, getter, setter, propriedades, encapsulamento, es5, dom]
skill: lang-dynamic
status: stub
---

# Getter e setter (JavaScript)

Uma propriedade que parece um campo comum, mas roda uma função ao ser lida (getter) ou escrita (setter). `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/get

```js
var pessoa = {
  _nome: 'Fernando',
  get nome() { return this._nome; },            // pessoa.nome
  set nome(v) { this._nome = String(v).trim(); } // pessoa.nome = '  Ana '
};
```

- **Desde o ES5:** literal com `get`/`set` e `Object.defineProperty(obj, 'x', { get, set })`. Em classes (ES2015), `get x()` e `set x(v)`.
- **Propriedade de dados × de acesso:** a primeira guarda um valor; a segunda tem `get`/`set` no descritor (`Object.getOwnPropertyDescriptor`).
- **Só getter:** atribuir não faz nada fora do [[wiki/concepts/modo-estrito-javascript|modo estrito]] e lança `TypeError` dentro dele (verificado no Node 22: no modo normal `p.x = 2` deixa `p.x` em 1).
- **Para que serve:** validar ou converter na escrita, calcular na leitura, manter a interface de campo enquanto a implementação muda ([[wiki/concepts/encapsulamento]]).
- **Convenção de nomes:** fora da sintaxe `get`/`set`, métodos `getX()`/`setX(v)` fazem o mesmo papel com chamada explícita (padrão do Java).

## No DOM

Muitas propriedades do DOM são getters/setters no protótipo: `input.value`, `element.className`, `textContent`, `innerHTML`. Verificado no navegador do app (Chromium): `Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')` tem `get` e `set`, e o input não tem `value` como propriedade própria. Por isso escrever `input.value` atualiza a tela: o setter chama o navegador ([[wiki/concepts/dom]]).

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] apresenta getter e setter pelo `value` de um input: "sempre que eu utilizo somente o value [...] eu estou utilizando um getter"; com `input.value = 'Fernando Daciuk'`, "eu estou utilizando ele como setter". Pelo nome: "tudo que começou com get significa que está pegando algum dado", e começar "com set [...] significa que você está atribuindo". A aula não mostra como criar um getter próprio.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-atributos]], os atributos refletidos "são getters e setters": `main.className` lê, `main.className = 'ross'` troca a classe. "Quando você usa a atribuição, o sinal de igual, ele vira um setter." Ver [[wiki/concepts/atributos-vs-propriedades-dom]].

## O padrão de design e a crítica de Ousterhout

Os métodos `getFoo`/`setFoo` do Java e a crítica da 19.6 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] (métodos rasos, exposição de implementação) estão em [[wiki/concepts/getters-e-setters]]. A sintaxe `get`/`set` do JavaScript enfraquece o argumento a favor do padrão: um campo público vira acessor sem mudar quem lê.

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml]], "essa propriedade innerHTML é um getter e um setter": lida, devolve string; atribuída, a string vira HTML ([[wiki/concepts/innerhtml]]).

## Key sources

- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: value do input como getter e setter; prefixos get e set
- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: className como getter e setter
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.6: ligação com o padrão getFoo/setFoo e sua crítica
- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: innerHTML como getter e setter
