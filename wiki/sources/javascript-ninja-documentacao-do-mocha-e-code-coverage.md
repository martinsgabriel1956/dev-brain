---
type: source
title: "Documentação do Mocha e code coverage (JavaScript Ninja, semana 33, vídeo 06)"
aliases: ["JS Ninja Mocha e coverage", "06 - Documentação do Mocha e Code Coverage (semana 33)", "JS Ninja Istanbul"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, testes, mocha, hooks, before-each, done, testes-assincronos, code-coverage, istanbul, nyc, c8, teste-unitario, atom, es5, lang-dynamic]
skill: tech-mentor-testing
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-documentacao-do-mocha-e-code-coverage.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Documentação do Mocha e code coverage (JavaScript Ninja, semana 33, vídeo 06)

## TL;DR

Sexto e último vídeo da semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 20 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Passeia pela documentação do [[wiki/entities/mocha|Mocha]] e mede a cobertura do `sum` com o [[wiki/entities/istanbul|Istanbul]], comentando e descomentando testes.

- **Site do Mocha:** roda no browser, suporta async e promises, gera *coverage reporting*; `describe` aninhado aparece indentado; bibliotecas de asserção: should.js, expect.js, `assert`, [[wiki/entities/chai|Chai]] ("tinha a documentação mais completa").
- **Async com `done`:** o teste recebe `done` e o chama no fim (o exemplo da doc salva um usuário no banco); só então o Mocha decide se passou ([[wiki/concepts/javascript-assincrono]]).
- **Hooks:** `before` (uma vez, antes de todos), `after` (uma vez, no fim), `beforeEach` e `afterEach` (em volta de cada `it`); demo com `console.log` mostra a ordem ([[wiki/concepts/shared-fixture]]).
- **Code coverage:** "verificar quanto do teu código está coberto por teste" ([[wiki/concepts/cobertura-de-codigo]]). `npm install -g istanbul`; Mocha local (`--save-dev`); `istanbul cover node_modules/.bin/_mocha`.
- **Quatro métricas:** statements (instruções), branches (if, while, for, switch), functions, lines. Com os cinco testes: 100% em tudo. A pasta `coverage` tem um relatório HTML que conta quantas vezes cada linha rodou (servido com `http-server -p 9000`).
- **Cobertura subindo:** só o teste "é uma função" → 36% de statements, 0% de branches e de functions; ligando os testes um a um → 81/75/100/81 → 100%.
- **Cobertura não garante:** um teste como `expect(1)` sem asserção "não vai testar nada" e ainda assim cobre. Testes precisam ser limpos, pequenos e testar uma parte por vez: "isso se chama testes unitários" ([[wiki/concepts/criterios-de-bom-teste]]).
- **Plugin de coverage do Atom** pinta as linhas sem cobertura (lê a pasta `coverage`, então é preciso rodar o Istanbul de novo).
- **Desafio da semana 33:** continuar o projeto final.

## Key Claims

### Mocha

- "Você pode utilizar isso aqui, um `describe` dentro do outro, para organizar."
- `done`: "Ele é um método de resposta pra dizer [ao] Mocha que, quando executa ele ali, que você terminou a sua função [...] aí que ele vai finalizar esse teste, pra dizer se passou a tua asserção ou não."
- "O `before`, ele roda antes de todos os testes [...] O `after` vai executar depois de rodar todos os testes." `beforeEach`: "antes de cada teste eu preciso executar alguma coisa [...] [a]locar algum dado"; `afterEach`: "limpar uma variável qualquer depois de cada teste".

### Istanbul

- "Um módulo chamado Istanbul, que ele vai fazer esse teste de cobertura pra gente, pra mostrar [...] isso aqui falta cobrir, isso aqui já está coberto."
- "Como a gente vai utilizar o Mocha, a gente precisa utilizar o `_mocha` [...] No Windows ele pode ter alguns problemas se você não tiver instalado no local."
- "Eu tenho 100% de cobertura para os meus statements, no caso, que são as minhas instruções [...] para branches [...] que são ifs, while, for [...] para todas as minhas funções [...] para as minhas linhas."
- Com um teste só: "36 por cento dos meus statements [...] 0 por cento de branches, de zero por cento de functions"; o `module.exports` e a declaração da função contam como executados.
- "Esse aqui não está coberto por testes, ou seja, ele não tá entrando aqui."

### Limites da cobertura e teste unitário

- "O coverage [...] não vai garantir que o teu código tenha funcionando 100%, mas ele pode te dar uma boa garantia [...] Porque você pode ter escrito um teste que ele não testa realmente."
- "Esses testes [...] são testes de unidade, que eles testam uma única parte do teu código por vez."
- "A ideia do teste é exatamente essa: ele serve para automatizar aquilo que você faria manualmente. E, de quebra, você ainda ganha [...] uma pequena documentação do teu código."

## Precisões e tensões com a wiki

Skill tech-mentor-testing: `references/test-strategy-risk-architecture.md` (§10, "Test Coverage como Métrica Enganosa": teste sem asserção cobre e não prova nada; cobertura como piso, não meta; mutation score como métrica real) e `references/testing-emerging-topics-2026.md` (`node:test` com cobertura embutida). Conferido no Node 22 com `mocha@12`, `chai@4`, `nyc@18` e `c8` sobre o `sum` reconstruído.

1. **Istanbul está abandonado.** `npm view istanbul deprecated` responde "This module is no longer maintained, try this instead: npm i nyc". Hoje: **nyc** (o Istanbul novo), **c8** (cobertura nativa do V8), `node --test --experimental-test-coverage`, ou a cobertura embutida do Vitest/Jest `[external]`.
2. **`_mocha` não existe mais.** No Mocha 12, `node_modules/.bin` só tem `mocha` (conferido). O `_mocha` existia porque o `mocha` antigo abria um processo filho, e o Istanbul só instrumentava o processo que ele mesmo iniciava `[external]`. Com nyc ou c8: `nyc mocha` / `c8 mocha`.
3. **Os números dependem da ferramenta.** Com só o teste "é uma função": **nyc** deu 12,5% statements / 0% branches / 0% functions / 16,7% lines; **c8** deu 22,2% / **100% branches** / 0% / 22,2%; a aula, com o Istanbul e o código dela, 36% / 0% / 0% / 36%. O c8 conta branch pelo que o V8 registra, e sem nenhuma execução da função ele não vê branch nenhum para errar. Comparar porcentagens entre ferramentas não faz sentido.
4. **100% de cobertura com um bug dentro.** Os cinco testes cobrem 100% (conferido com nyc e c8), e `sum(0, 5)` ainda devolve erro (ver [[wiki/sources/javascript-ninja-red-green-blue]]). É o argumento da própria aula, com um exemplo melhor que `expect(1)`: cobertura mostra o que *não* foi testado, não o que foi *bem* testado. Para medir a força das asserções, [[wiki/concepts/teste-de-mutacao]] (skill).
5. **`done` não é o único jeito:** o Mocha aceita devolver uma Promise ou usar `async function`; misturar `done` com Promise dá erro ("Resolution method is overspecified") `[external]`.
6. **`beforeEach` é o lugar do fixture fresco,** e `before` o do fixture compartilhado, que vaza estado entre testes se alguém o alterar ([[wiki/concepts/shared-fixture]]).
7. **"Teste unitário = uma parte por vez"** é a definição simples; a wiki registra o debate solitário × sociável e o que conta como "unidade" ([[wiki/concepts/unit-test-solitario-vs-sociavel]]).
8. **Atom foi descontinuado** pelo GitHub em dezembro de 2022 `[external]`. O equivalente hoje é a extensão de coverage do editor (VS Code: Coverage Gutters) ou a UI de cobertura do Vitest.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/mocha]]: o runner e seus hooks.
- [[wiki/entities/istanbul]]: a ferramenta de cobertura.
- [[wiki/entities/chai]]: a asserção recomendada.

## Concepts

- [[wiki/concepts/cobertura-de-codigo]]
- [[wiki/concepts/teste-de-mutacao]]
- [[wiki/concepts/criterios-de-bom-teste]]
- [[wiki/concepts/shared-fixture]]
- [[wiki/concepts/test-runner]]
- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/unit-test-solitario-vs-sociavel]]
- [[wiki/concepts/living-documentation]]

## Open Questions

- **"Conclusão pra você facilitar"**, **"Ideal, ele tem seu suporte no browser"** ("sua foz no Brasil"), **"Diferença de suingue e suporte. Pode escolher que tenho mais do que uma vez JavaScript"**: literais ou correções por contexto.
- **"de equações só"**, **"todas as cenas"** ("senhas"), **"fazendo você sonhos"**, **"Tenho o Mercedes"**: literais.
- **"um novo usuário, Luna"** ("Lula" na legenda; o exemplo da doc do Mocha usa `new User('Luna')`): correção por contexto.
- **"ele dá `beforeEach` do teste, `beforeEach` do teste inteiro"** e a sequência de hooks ("favoritismo", "St Tina Fey", "Let It Be", "laptop"): reconstruída pela ordem da demo.
- **"no meu colo, e começou: o rodo Istanbul"**, **"E olha que eu tenho milhares... tal Mocha. Beleza. E sabor"**, **"quando ele vai embora"**: literais.
- **"que, no caso, não entrou no lugar de instruções"**, **"ele está testando alguma coisa que seja parente"**, **"Falta duas linhas aqui [que] eu publiquei teste"**, **"100 influenciando no código"**: literais.
- **"Princípio no seu... decidem persistência testes unitários"**: literal.
- **O plugin do Atom ("ele, como forte", "Ele convence, no caso, do disco", "como INFO, jogou de novo")**: nome não recuperável; literal.
- **"me mandou um e-mail, abriu mais de videogame, comentando que é um pouco ético"**, **"Minha vida está quente"**, **"é quase de está"**: literais.

## Raw quotes

- "Você pode ter escrito um teste que ele não testa realmente."
- "Ele serve para automatizar aquilo que você faria manualmente."
