---
type: entity
title: "Mocha"
aliases: ["Mocha.js", "mocha", "mochajs"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 6
tags: [javascript, nodejs, testes, test-runner, describe-it, hooks, ferramenta]
skill: tech-mentor-testing
status: stub
---

# Mocha

Test runner de JavaScript para Node e navegador (mochajs.org). Não traz asserções: usa o `assert` do Node ou uma biblioteca como [[wiki/entities/chai|Chai]] ([[wiki/concepts/test-runner]]).

## Como o JavaScript Ninja usa

Na semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]], de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]:

- **Instalação:** `npm install -g mocha`; depois local com `--save-dev`, por causa do Istanbul ([[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]], [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]).
- **Interface BDD:** `describe(descrição, callback)` agrupa; `it(descrição, callback)` é um teste; `describe` aninha. Rodar `mocha` sem argumentos executa a pasta `test` ([[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]).
- **Saída:** verde passa, vermelho falha, e a lista de descrições vira documentação do módulo ([[wiki/sources/javascript-ninja-red-green-blue]], [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]).
- **Async com `done`** e **hooks** `before`, `after`, `beforeEach`, `afterEach` ([[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]).

## Hoje

Versão 12 no npm (conferido em 2026-12-03). O binário `_mocha`, que a aula usa com o Istanbul, não existe mais em `node_modules/.bin`. Testes async também podem devolver Promise ou ser `async function` `[external]`. A interface "TDD" do Mocha (`suite`/`test`) é só outro vocabulário, não a prática ([[wiki/concepts/bdd]]). Para projeto Node puro, a skill tech-mentor-testing aponta `node:test` como alternativa sem dependência.

## Key sources

- [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]]: JavaScript Ninja, semana 33, vídeo 01: instalação global, `describe` e `it`
- [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]: JavaScript Ninja, semana 33, vídeo 02: pasta `test` padrão; primeiro vermelho
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: verde e vermelho na saída
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: saída como documentação
- [[wiki/sources/javascript-ninja-tdd-style-assert]]: JavaScript Ninja, semana 33, vídeo 05: Mocha rodando o `assert` do Node
- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: documentação, `done`, hooks e `_mocha` com Istanbul
