---
type: source
title: "Diferenças entre console.log e return (JavaScript Ninja, aula bônus, vídeo 05)"
aliases: ["JS Ninja console.log e return", "05 - Diferenças entre console.log e return (aula bônus)"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es5, funcoes, return, console, undefined, efeito-colateral, debugging, object-prototype-tostring, lang-dynamic]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-diferencas-entre-console-log-e-return.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-04
---

# Diferenças entre console.log e return (JavaScript Ninja, aula bônus, vídeo 05)

## TL;DR

Quinto vídeo da aula bônus do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Uma dúvida recorrente dos alunos: `console.log` dentro da função não é o resultado dela.

- **O exemplo:** uma função que checa o tipo com `Object.prototype.toString` ([[wiki/concepts/object-prototype-tostring-javascript]]) e faz `console.log` de `true`/`false` em vez de retornar.
- **No console parece certo,** mas `var resultado = funcao(1)` recebe `undefined`, e `alert(resultado)` mostra `undefined`: "a função não retorna nada" ([[wiki/concepts/funcoes-javascript]]).
- **A regra:** "funções devem sempre retornar valores utilizando a palavra-chave" `return`. Com `return`, o valor vai para a variável, para o `alert`, para onde for.
- **`console.log` serve para debugar** e para isso só. O usuário não vê o console; quem vê é o dev. "Esqueça o `console.log` [...] em produção" ([[wiki/concepts/console-api]], [[wiki/concepts/debugging]]).
- Pode ter `console.log` dentro da função para inspecionar, desde que ela também retorne.
- O vídeo seguinte é sobre objetos.

## Key Claims

- "Sempre, numa função, você deve utilizar pra retornar um valor, ou então ele, nunca o `console.log`."
- "Ele recebe `undefined`. Por que que ele recebia `undefined`? É aqui que vem a grande sacada: funções devem sempre retornar valores."
- "Ele vai mostrar `undefined`, porque a função não retorna nada. Ela só está mostrando no `console.log` o valor."
- "O `console.log`, ele serve somente para você debugar. Ou seja, para você visualizar no console alguma informação."
- "O usuário que está usando o sistema, ele não está vendo o console [...] Quem vai utilizar o console é você."
- "O `console.log` não serve para retornar o valor na função. Somente para mostrar mensagens no console."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nodejs-tooling-runtime.md` (logging com pino/winston) e `references/nodejs-diagnostics.md`. Conferido no Node 22: `function isNum(v){ console.log(Object.prototype.toString.call(v) === '[object Number]') }` imprime `true` e `var r = isNum(1)` deixa `r` como `undefined`.

1. **"Sempre retornar"** é a regra para funções que *calculam*. Funções cujo trabalho é o efeito (gravar, desenhar, registrar evento) retornam `undefined` sem problema; o erro da aula é misturar as duas coisas, calcular e só imprimir ([[wiki/concepts/efeito-colateral]]).
2. **"Nunca em produção" vale para o browser.** No servidor, log é observabilidade, mas por um logger estruturado (pino, winston) com nível, não `console.log` solto (skill, `nodejs-tooling-runtime.md`). No frontend, o ESLint tem `no-console` e o build pode remover as chamadas (`drop_console` no compress do UglifyJS/Terser) `[external]`.
3. **Testar o retorno é o que a semana 33 fez:** `expect(sum(1, 9)).to.equal(10)` só funciona porque `sum` retorna ([[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.

## Concepts

- [[wiki/concepts/funcoes-javascript]]
- [[wiki/concepts/console-api]]
- [[wiki/concepts/efeito-colateral]]
- [[wiki/concepts/debugging]]
- [[wiki/concepts/object-prototype-tostring-javascript]]

## Open Questions

- **"Você vai passar aqui infantil"** e **"o objeto do produto infantil"**: literais; o nome da função não é recuperável.
- **"`Object.prototype.`"** ("o bilhete Frota TAP ponto") e **"igual o object"** ("igual o bilhete"): correções por contexto.
- **"true e false"** ("tudo é falso"), **"true"** ("TRU", "thru", "truque"), **"`undefined`"** ("definitivo", "onde falei", "default"), **"`alert`"** ("Wallet"): correções por contexto.
- **"um número por dia"**, **"sobre o destino do vídeo"**, **"mais cheinha"**, **"o método The West Wing"**, **"Estão gentilmente em castelhano"**, **"passar treinando"**, **"o mineiro"**, **"pra China"**, **"um primeiro objeto minúsculo"**: literais.
- **"Ele mostrou tudo e mostrou a falsidade"**, **"Ao centro, ele tornava o Alex"**, **"ele vai ter um lastro"**, **"era desci no aqui"**: literais.
- **"esse console é controlado"**, **"o console contudo"**, **"esse console pontuar aqui"**, **"em que se vê tela"**: literais.

## Raw quotes

- "Funções devem sempre retornar valores."
- "O usuário [...] não está vendo o console."
