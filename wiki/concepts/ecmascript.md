---
type: concept
title: "ECMAScript (ES6, ES2015 e as edições anuais)"
aliases: ["ES", "ES6", "ES2015", "ES6+", "ECMA-262", "TC39"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 13
tags: [ecmascript, javascript, es6, es2015, tc39, especificacao]
skill: lang-dynamic
status: stub
---

# ECMAScript

Especificação da linguagem que os navegadores e o Node implementam como [[wiki/entities/javascript]]. O documento é o ECMA-262, publicado pela Ecma International e escrito pelo comitê técnico TC39. `[external]` https://tc39.es/ecma262/, https://ecma-international.org/technical-committees/tc39/

## Edições

| Nome | Ano | Destaques |
|---|---|---|
| ES3 | 1999 | base dos navegadores dos anos 2000 |
| ES4 | — | abandonada em 2008 |
| ES5 | 2009 | `"use strict"`, `JSON`, `Array.prototype.forEach`/`map`/`filter` |
| ES6 = ES2015 | 2015 | `let`/`const`, arrow functions, classes, módulos (`import`/`export`), promises, template strings, desestruturação |
| ES7 = ES2016 | 2016 | `**`, `Array.prototype.includes` |
| ES8 = ES2017 | 2017 | async/await, `Object.entries`/`values` |

`[external]` Desde 2015 o nome oficial é o ano; "ES7", "ES8" são apelidos. A regra "último dígito do ano mais um" só vale até ES10 = ES2019. "ES6+" é o JavaScript moderno: tudo do ES2015 em diante.

## Como uma novidade entra

Cada proposta passa pelos estágios 0 a 4 do TC39. No estágio 4 entra na edição do ano seguinte. Navegadores e o [[wiki/entities/typescript]] costumam implementar a partir do estágio 3. `[skill: lang-dynamic]` Exemplo recente: a API Temporal chegou ao Stage 4 em março de 2026 e vem ligada por padrão no Node 26.

## Especificação × ferramentas × APIs da web

- **Ferramentas não são edições.** Babel e Webpack não "vieram" com o ES6. O Babel traduz sintaxe nova para navegadores antigos, e o Webpack empacota módulos ([[wiki/concepts/transpilador]], [[wiki/concepts/pipeline-de-assets]]).
- **DOM e `fetch` não são ECMAScript.** São APIs da plataforma web (WHATWG/W3C) ([[wiki/concepts/dom]]). O que tornou o [[wiki/concepts/jquery]] dispensável foi a soma das duas coisas.

## No FrontPUSH

Em [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]], [[wiki/entities/nasser|Násser]] diz que "esse ES vem de ECMAScript", a "organização" que "gerencia o JavaScript", e que as versões seguem "o ano, só que mais um" (ES6 = 2015, ES7 = 2016, ES8 = 2017). Webpack, Babel, arrow functions e async/await aparecem juntos como "conceitos [que] vieram mais nessas versões"; só os dois últimos são da especificação.

Em [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]], o ES6 aparece duas vezes como divisor: "antes do ES6 só existia o var" e a template string é "uma sintaxe do próprio ES6 para frente". As duas estão certas (ES2015).

Em [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]], a arrow function, anunciada como novidade do ES6+ na aula 01, é mostrada na prática (ES2015).

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], o *method shorthand* (`area() {}`) é apresentado como notação que "já vem com o JavaScript 6": correto, é do ES2015. Os métodos de `String` e `Number` também são da especificação, não do navegador.

## No JavaScript Ninja, semana 8, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]], a aula mostra `func.name` vazio para `var func = function () {}`. `[external]` O ES2015 mudou isso: a especificação passou a inferir o nome de funções anônimas a partir da variável, propriedade ou parâmetro padrão que as recebe, e no Node 22 o resultado é `'func'` (verificado). Exemplo de como uma edição muda o que uma aula antiga mostra.

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], o `'use strict'` é apresentado como novidade do ES5 para corrigir "problemas" do ES3. A aula chama o ECMAScript de "consórcio" que cria os padrões; `[external]` é a especificação (ECMA-262), publicada pela Ecma International via TC39. Também diz que o IE 8 já roda ES5: o IE 8 tinha só partes, o ES5 completo veio no IE 9 e o modo estrito no IE 10 ([[wiki/concepts/modo-estrito-javascript]]).

## Na aula bônus do JavaScript Ninja (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]], o ES6 é "uma nova forma" que traz features e não remove nada do ES5; o curso inteiro segue válido. A aula diz que a linguagem é "mantida pela comunidade" e que "pouca coisa mudou" em 20 anos; as duas coisas pedem precisão: o TC39 decide, com propostas abertas, e desde 2015 sai uma edição por ano. Recurso depreciado raramente some, pelo princípio de não quebrar a web (`RegExp.$1` ainda funciona no Node 22, conferido).

## Key sources

- [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]]: FrontPUSH, módulo de JavaScript, aula 01: ES vem de ECMAScript; versões por ano
- [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]]: FrontPUSH, JavaScript aula 02: let/const e template string como ES6
- [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]]: FrontPUSH, JavaScript aula 04: arrow functions
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: method shorthand do ES2015
- [[wiki/sources/frontpush-intro-modulo-reactjs]]: FrontPUSH, React aula 01: o módulo "JavaScript ES6+" como pré-requisito do React
- [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]: FrontPUSH, React aula 02: JS "ganhou muita força" depois das atualizações do ECMAScript
- [[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]]: FrontPUSH, React aula 06: novas sintaxes do ECMAScript que o browser "demora para poder entender"
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: JavaScript Ninja, semana 8, vídeo 01: inferência de Function.name no ES2015 desatualiza a demonstração
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict como novidade do ES5; ECMAScript chamado de consórcio; IE 8 × ES5
- [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]]: JavaScript Ninja, aula bônus, vídeo 01: ES6 não torna o ES5 obsoleto; depreciado ≠ removido

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

O módulo 02 chama de "JavaScript de próxima geração" o ES2015 e propostas da época ([[wiki/sources/react-the-complete-guide-modulo-02-01-introducao]]). Datas que a aula não dá: spread de objeto é ES2018 (por isso o erro no JSBin, [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]); campos de classe, ES2022, rodavam só com Babel em 2017 ([[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-01-introducao]]
- [[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]
- [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]
