---
type: source
title: "TDD style: o assert do Node e as asserções do Chai (JavaScript Ninja, semana 33, vídeo 05)"
aliases: ["JS Ninja TDD Style", "05 - TDD Style (semana 33)", "JS Ninja assert.equal strictEqual"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, testes, tdd, bdd, assert, chai, expect, should, deep-equal, strict-equal, igualdade, es5, lang-dynamic]
skill: tech-mentor-testing
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-tdd-style-assert.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# TDD style: o assert do Node e as asserções do Chai (JavaScript Ninja, semana 33, vídeo 05)

## TL;DR

Quinto vídeo da semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Mostra o "formato TDD" (`assert`) ao lado do "formato BDD" (`expect`) e passeia pelas documentações do `assert` do Node e do [[wiki/entities/chai|Chai]].

- **`assert.equal(sum(20, 30), 50, 'message')`**: valor obtido, valor esperado, mensagem. Com 60, falha com "AssertionError: message".
- **BDD "é basicamente uma evolução do TDD"**: `expect(sum(20, 30)).to.equal(50)` diz a mesma coisa e "facilita a leitura" ([[wiki/concepts/bdd]]).
- **`equal` usa `==`:** `assert.equal(sum(20, 30), '50')` passa. **`strictEqual` usa `===`** e falha ([[wiki/concepts/igualdade-javascript]]).
- **Doc do Node (`nodejs.org/api/assert.html`, versões 4.4.x LTS e 5.x na tela):** `deepEqual` (profundo, `==`), `deepStrictEqual` (profundo, `===`), `throws`, `doesNotThrow`.
- **Doc do Chai (`chaijs.com`):** `expect` e `should` são o estilo BDD; as palavras de encadeamento (`to`, `be`, `been`, `is`, `that`, `which`, `and`, `has`, `have`, `with`, `at`, `of`, `same`) "não retornam basicamente nada", servem para a leitura; `not`, `deep`, `property`, `any`/`all.keys`, `a`/`an`.
- **O Chai também tem `assert`** (o "formato TDD"), com expressão e mensagem. "O Chai é uma ferramenta bastante poderosa para escrever as asserções de teste."

## Key Claims

### assert do Node

- "Esse método `assert`, ele é padrão do Node."
- "O primeiro parâmetro da asserção é o valor que você vai chamar [...] O segundo parâmetro é o valor que você espera ter [...] E o terceiro parâmetro é uma mensagem."
- `equal`: "ele testa igualdade com igual igual. Ele não tem esse tipo. Então, 20 mais 30, ainda que utilize o 50 como string, ele vai retornar [...] que é igual a 50."
- `strictEqual`: "Ele faz a igualdade utilizando três sinais de igual [...] testar tanto o valor do resultado como o tipo."
- `deepEqual` "serve para testar quando você tem um objeto [...] [com] várias camadas, vários níveis"; `deepStrictEqual` faz o mesmo "de forma estrita, usando três iguais".

### Chai

- "Eles não retornam basicamente nada. Eles servem só para você fazer isso aqui que a gente fez: isso `to.be` [...] só para facilitar a leitura."
- Exemplos da doc: `expect(foo).to.not.equal('bar')`, `to.not.throw(Error)`, `to.have.property('foo')`, `to.deep.equal(...)`, `to.have.deep.property('foo.bar.baz')`, `to.have.any.keys(...)`.

## Precisões e tensões com a wiki

Skill tech-mentor-testing: `references/test-patterns-tdd-bdd.md` (BDD como prática) e `references/testing-emerging-topics-2026.md` (`node:assert/strict` com `node:test`). Conferido no Node 22 com `chai@4`: `assert.equal(50, '50')` passa; `assert.strictEqual(50, '50')` lança; `expect(obj).to.have.deep.property('foo.bar.baz', 'x')` **falha** e `to.have.nested.property('foo.bar.baz', 'x')` passa.

1. **"Formato TDD" e "formato BDD" são estilos de asserção, não as práticas.** É a nomenclatura do Chai: "chain-capable BDD styles" (`expect`/`should`) e "TDD assert style" `[external]` (chaijs.com). Dá para fazer TDD com `expect` e escrever `assert` sem TDD nenhum. A prática BDD é outra coisa (especificação em linguagem de negócio) ([[wiki/concepts/bdd]], [[wiki/concepts/tdd]]).
2. **`assert.equal` é legado.** A doc atual do Node marca `equal`/`deepEqual`/`notEqual` como "legacy assertion mode" e recomenda o modo estrito: `require('node:assert/strict')`, em que `equal` já vira `strictEqual` `[external]` (nodejs.org/api/assert.html). O exemplo da aula, em que `'50'` passa, é o motivo.
3. **`deep.property('a.b.c')` mudou no Chai 4 (2017):** o caminho com pontos passou a ser `nested.property`, e `deep` passou a significar igualdade profunda do valor `[external]`. A sintaxe mostrada na aula (doc do Chai 3) falha no Chai atual (conferido).
4. **O primeiro argumento do `assert.equal` é o valor obtido (`actual`), o segundo o esperado.** A fala troca as bolas em um momento ("o primeiro parâmetro é o que você está testando [...] o segundo é um valor que você passou", vídeo 02); a ordem importa para a mensagem de erro.
5. **A versão do Node na tela (4.4.x LTS, 5.x)** data a gravação entre 2015 e 2016, coerente com as semanas anteriores (projeto final gravado em 8/11/2015, segundo [[wiki/entities/fernando-daciuk]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/chai]]: `expect`, `should` e `assert`.
- [[wiki/entities/nodejs]]: o módulo `assert` embutido.

## Concepts

- [[wiki/concepts/tdd]]
- [[wiki/concepts/bdd]]
- [[wiki/concepts/igualdade-javascript]]
- [[wiki/concepts/test-runner]]

## Open Questions

- **"Você vai invocar a Walk Talk e falar nele"** (`assert`?), **"que eu aceite, tenho a sorte de ter"**, **"o valor que você dá, sua, da sua, nada menos do que deveria"**: literais.
- **"Ele esperava que eu tenho verdinho 60"**, **"estou na minha asserção, por mês"**, **"Não se pode executar aqui um Mocha"**, **"um que essa linha aqui"**: literais.
- **"se não remover esse time daqui"**: provavelmente as aspas de `'50'`; literal.
- **"Eu sou louco: eu tiro três vezes esses métodos"**, **"A gente vai mudar toda a documentação"**, **"o monte, o melhor do meu browser"**, **"documentação aqui em blogs"**: literais.
- **"a versão 1.5... 2.0, que é uma versão mais estável"**: a legenda embaralhou a versão (5.x?); literal.
- **"o `assert` que foi eu. Quando você quer que eu fale"**, **"o método puxar"**, **"o método do descalabro"**, **"a nossa mensagem tinha reis e reis, então uma rede em branco também sou reis"**: literais (o exemplo do `assert` do Chai).
- **"propriedade de elevação"**, **"O uso, o `x`"**: literais.

## Raw quotes

- "Ele testa igualdade com igual igual. Ele não tem esse tipo."
- "Eles não retornam basicamente nada."
