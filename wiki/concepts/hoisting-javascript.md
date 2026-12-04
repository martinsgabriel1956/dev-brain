---
type: concept
title: "Hoisting (JavaScript)"
aliases: ["hoisting", "içamento", "elevação", "içar declarações", "temporal dead zone", "zona morta temporal", "TDZ", "function declaration", "function expression", "função literal"]
date_created: 2026-11-26
date_updated: 2026-12-04
source_count: 6
tags: [javascript, escopo, funcoes, var, let, const, hoisting]
skill: lang-dynamic
status: draft
---

# Hoisting (JavaScript)

Antes de executar um escopo (script, módulo, função ou bloco), o motor registra todas as declarações dele. O efeito é como se elas subissem para o topo do escopo `[external]` (https://developer.mozilla.org/en-US/docs/Glossary/Hoisting). O código não se move: é a fase de criação do escopo que acontece antes da primeira linha rodar.

| Declaração | O que sobe | Usar antes da linha |
|---|---|---|
| `function f() {}` | nome e corpo | funciona |
| `var x = 1` | só o nome, com `undefined` | dá `undefined` |
| `var f = function () {}` | só o nome `f`, com `undefined` | `TypeError: f is not a function` |
| `let` / `const` / `class` | o nome, sem valor (zona morta temporal) | `ReferenceError: Cannot access 'x' before initialization` |

Por isso uma `function` escrita depois do `return` ainda pode ser chamada pelo `return`. O `return` interrompe a execução, mas as declarações já foram registradas. O mesmo não vale para uma função em `var`/`const` ([[wiki/concepts/var-let-const]], [[wiki/concepts/arrow-functions]]).

Hoisting é por escopo: a `function` declarada dentro de outra sobe só até o topo da função de fora, e continua invisível fora dela ([[wiki/concepts/escopo-javascript]]). Guias de estilo costumam proibir o uso antes da declaração (`no-use-before-define` do ESLint) mesmo quando funciona `[external]`.

## No JavaScript Ninja, semana 9, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-funcoes]], `return sum()` vem antes de `function sum() {}` e funciona, contra a expectativa de `undefined` da própria aula ("tudo que acontece depois do return o JavaScript simplesmente ignora"). "Que magia é essa?" A aula dá o nome, hoisting, e deixa a explicação para o vídeo seguinte. Verificado no Node 22: com as variáveis também depois do `return`, o resultado vira `NaN`, porque só o nome delas sobe.

## No JavaScript Ninja, semana 9, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-hoisting]], a explicação: tradutores chamam de "içamento ou elevação, algo que você está movendo para cima". A "função literal" (a declaração) sobe inteira e vale "para todo o escopo da função"; a função atribuída a `var` sobe "como um undefined" e dá "is not a function" quando chamada antes da atribuição (`TypeError`, verificado). Com variáveis, `console.log` antes de `var x = 10` mostra `undefined`, e uma variável nunca declarada dá "não foi definida" (`ReferenceError`). A dica da aula: variáveis no início da função, depois as funções, `return` na última linha. `[external]` É o conselho da era `var` (Crockford, JSLint); com `let`/`const` se declara perto do uso, e a zona morta temporal pega a leitura antecipada.

## No JavaScript Ninja, semana 9, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-iife]], a mesma distinção entre declaração e expressão decide outra coisa: só a expressão pode ser invocada no lugar ([[wiki/concepts/iife|IIFE]]). A IIFE não é içada, porque não declara nome no escopo de fora.

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]], o [[wiki/concepts/typeof-javascript|typeof]] aparece sem a zona morta temporal. Verificado: `typeof naoDeclarada` dá `'undefined'`, mas `typeof y` antes de `let y` dá `ReferenceError: Cannot access 'y' before initialization`.

## No JavaScript Ninja, semana 15, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser]], o trecho sobre um `console.log` "no começo da função" está truncado na legenda. `[external]` Se a função declara `var name` mais abaixo, a local já existe desde o início como `undefined` e esconde a global: o log antecipado mostra `undefined`.

## Key sources

- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: JavaScript Ninja, semana 9, vídeo 01: função declarada depois do return funciona; nome anunciado
- [[wiki/sources/javascript-ninja-hoisting]]: JavaScript Ninja, semana 9, vídeo 02: declaração × expressão; var sobe como undefined; declarar no topo
- [[wiki/sources/javascript-ninja-iife]]: JavaScript Ninja, semana 9, vídeo 03: IIFE é expressão; não cria nome no escopo
- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: typeof na zona morta temporal dá ReferenceError
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: console.log antes do var local mostra undefined, não a global

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-02-let-e-const]], `let` e `const` "mudam algo por trás dos panos sobre o escopo"; a aula não fala da zona morta temporal, que é a diferença de hoisting em relação a `var`.

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-02-let-e-const]]
