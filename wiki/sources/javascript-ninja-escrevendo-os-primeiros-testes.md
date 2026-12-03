---
type: source
title: "Escrevendo os primeiros testes (JavaScript Ninja, semana 33, vídeo 02)"
aliases: ["JS Ninja primeiros testes", "02 - Escrevendo os primeiros testes (semana 33)", "JS Ninja Chai expect"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, testes, tdd, bdd, mocha, chai, expect, should, assert, baby-steps, red-green-refactor, devdependencies, module-exports, es5, lang-dynamic]
skill: tech-mentor-testing
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-escrevendo-os-primeiros-testes.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Escrevendo os primeiros testes (JavaScript Ninja, semana 33, vídeo 02)

## TL;DR

Segundo vídeo da semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 12 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Primeiro ciclo de [[wiki/concepts/tdd|TDD]] completo: teste que falha, `module.exports` mínimo, teste passando.

- **Pasta `test`:** é onde o [[wiki/entities/mocha|Mocha]] procura por padrão; "não é obrigatório, mas é interessante manter [...] um padrão".
- **Primeiro teste:** "o módulo deveria ser uma função", com descrição em inglês começando por *should*; `require('../src/sum.js')`.
- **Asserção:** algo "que vai garantir que aquilo [...] que você está escrevendo é verdadeiro". Biblioteca: [[wiki/entities/chai|Chai]], instalada com `npm install --save-dev chai` (vai para `devDependencies`, "dependência somente de desenvolvimento") ([[wiki/concepts/package-json]]).
- **`var expect = require('chai').expect`** e `expect(sum).to.be.a('function')`: "eu espero que o `sum` seja uma função".
- **BDD × TDD:** BDD "é basicamente o TDD [...] escrito de uma forma bonitinha", "só uma forma um pouco diferente [de] você escrever os testes" ([[wiki/concepts/bdd]]). Comparação com `assert` prometida para o vídeo 05.
- **Red:** `mocha` mostra "nenhum teste passou e um teste falhou", com AssertionError (o `require` de um arquivo vazio devolve `{}`).
- **Baby steps:** "fazer com que o teste passe com o mínimo de código possível" → `module.exports = function () {}` com `'use strict'` no topo.
- **Red, Green, Refactor ("podemos chamar de Blue"):** refatorar é reescrever "de forma a remover a duplicação, ou melhorar o teu código, mas [...] não escreve a funcionalidade nova"; os testes "têm que continuar passando" ([[wiki/concepts/refatoracao]]).

## Key Claims

### Estrutura e primeiro teste

- "A única coisa que você precisa é que os teus testes estejam dentro do diretório `test`. Mas também não é obrigatório."
- Descrição em inglês "porque o módulo que vai utilizar para fazer testes, ele vai em inglês, que é o módulo `expect` e o módulo `should`".

### Chai e devDependencies

- "Existem vários módulos para fazer o teste, mas a gente vai utilizar um módulo chamado Chai, que é o módulo que a gente vai utilizar para fazer as nossas asserções."
- `--save-dev` "vai salvar um módulo [...] como `devDependencies`, ou seja, dependência somente de desenvolvimento. Você não usa em produção."

### O ciclo

- "Você escreveu um teste que falhe, exatamente como a gente fez, para uma funcionalidade que você precisa."
- "Eu vou escrever um mínimo de código possível para que esse cara me retorne uma função."
- "A primeira coisa que você precisa fazer é fazer o Red: escrever um teste que venha a falhar. Segundo passo: com um baby step [...] fazer com que aquele código venha a passar."
- "Os testes têm que continuar passando. Eles não podem falhar, eles não podem quebrar."

## Precisões e tensões com a wiki

Skill tech-mentor-testing: `references/test-patterns-tdd-bdd.md` (red-green-refactor; BDD como especificação em linguagem de domínio, Gherkin). Conferido no Node 22 com `mocha@12` e `chai@4` (scratchpad): `expect(sum).to.be.a('function')` passa e falha como na aula.

1. **"BDD é TDD bonitinho" mistura duas coisas.** No [[wiki/entities/chai|Chai]], "BDD" é o nome do *estilo de asserção* encadeado (`expect`/`should`), e "TDD" o do estilo clássico (`assert`); no Mocha, "BDD" é a interface `describe`/`it` e "TDD" a `suite`/`test` `[external]` (chaijs.com, mochajs.org). A *prática* BDD (Dan North, 2006) começou mesmo como releitura do TDD com *should* no lugar de *test*, mas virou especificação de comportamento em linguagem de negócio, escrita com PO e QA (Given/When/Then) (skill). Escrever `expect(...).to.be` não faz um time praticar BDD ([[wiki/concepts/bdd]]).
2. **"Baby steps" tem nome no livro de Kent Beck:** devolver o valor fixo é *Fake It ('Til You Make It)*, e o segundo exemplo que força generalizar (vídeo 03) é *Triangulation* `[external]` (*TDD by Example*, 2002) ([[wiki/entities/kent-beck]]).
3. **Refactor vale também para os testes,** não só para o código de produção (skill: pular o refactor acumula débito).
4. **Chai hoje:** a versão atual (6.x) é ESM puro (`"type": "module"`, conferido com `npm view`); `require('chai')` só funciona em Node com `require(esm)` (22.12+) ou fixando `chai@4`.
5. **Por que o primeiro teste falha:** `require` de um arquivo sem `module.exports` devolve `{}`; daí "esperava que o objeto [...] seja uma função" ([[wiki/concepts/modulos-nodejs]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/mocha]]: o test runner.
- [[wiki/entities/chai]]: a biblioteca de asserções.
- [[wiki/entities/kent-beck]]: nomeou os padrões do baby step (precisão externa).

## Concepts

- [[wiki/concepts/tdd]]
- [[wiki/concepts/bdd]]
- [[wiki/concepts/refatoracao]]
- [[wiki/concepts/test-runner]]
- [[wiki/concepts/package-json]]
- [[wiki/concepts/gerenciador-de-pacotes]]
- [[wiki/concepts/modulos-nodejs]]

## Open Questions

- **"jogando na meia final do Brasil"**, **"quando você tiver pelo menos três espécies"**, **"should... Mode lhe subi no chão"**, **"Vamos chamar de edição"**: literais.
- **"eu queria um backup [...] colocar a chave na linha de trabalho, fechado"** (um `package.json` com `{}`?), **"na última noite"**, **"ele vai tirar uma entrada `dependencies`"**: literais.
- **"deve discutir essas loucura"**, **"É isso que se mete que esse modelo aqui é: espera"**: literais.
- **O exemplo de `assert` "do The Lancet [...] assando no [...] Pior são gafanhotos [...] da Sony"**: a legenda perdeu o código; literal. O formato real aparece no vídeo 05.
- **"é uma má gestão, complicando demais, apaixonante"**, **"A gente vai utilizar a internet"**: literais.
- **"criar um fundo de solução para separar [...] de um reflexo andar"** (uma função nomeada `sum` separada do `module.exports`?): literal.

## Raw quotes

- "Escrevendo o mínimo de código possível, fazer com que aquele código venha a passar."
- "O teste tem que continuar passando."
