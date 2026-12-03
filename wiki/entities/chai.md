---
type: entity
title: "Chai"
aliases: ["Chai.js", "chai", "chaijs", "expect", "should"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 5
tags: [javascript, nodejs, testes, assercao, expect, should, assert, ferramenta]
skill: tech-mentor-testing
status: stub
---

# Chai

Biblioteca de asserções para JavaScript (chaijs.com), usada com um runner como o [[wiki/entities/mocha|Mocha]]. Tem três interfaces: `expect` e `should`, que o próprio Chai chama de "BDD styles" (encadeadas), e `assert`, o "TDD assert style" (clássico) `[external]`.

## Como o JavaScript Ninja usa

Na semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]], de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]:

- **Instalação e import:** `npm install --save-dev chai`; `var expect = require('chai').expect` ([[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]).
- **Asserções do `sum`:** `expect(sum).to.be.a('function')`, `expect(sum(1, 9)).to.equal(10)`, `expect(sum(1)).to.be.an('error')` ([[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]], [[wiki/sources/javascript-ninja-red-green-blue]]).
- **Tour da API:** palavras de encadeamento só para leitura (`to`, `be`, `is`, `that`, `have`...); `not`, `deep`, `property`, `keys`; e o `assert` do Chai ([[wiki/sources/javascript-ninja-tdd-style-assert]]).
- **Recomendação:** "tinha a documentação mais completa" ([[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]).

## Precisões

- **"BDD style" não é a prática [[wiki/concepts/bdd|BDD]];** é o nome do estilo de asserção.
- **Chai 4 (2017) separou `deep` de `nested`:** `to.have.deep.property('foo.bar.baz')`, da doc mostrada na aula, falha no Chai atual; o caminho com pontos é `nested.property` (conferido em 2026-12-03 com `chai@4`).
- **Chai 6 é ESM puro** (`"type": "module"` no npm, conferido): `require('chai')` precisa de Node com `require(esm)` ou de `chai@4`.

## Key sources

- [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]: JavaScript Ninja, semana 33, vídeo 02: `--save-dev chai`, `expect(...).to.be.a('function')`
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: `to.equal` e `to.be.an('error')`
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: os cinco testes do `sum`
- [[wiki/sources/javascript-ninja-tdd-style-assert]]: JavaScript Ninja, semana 33, vídeo 05: documentação, encadeamento, `deep` e o `assert` do Chai
- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: recomendado entre as bibliotecas de asserção do Mocha
