---
type: source
title: "Objeto arguments (JavaScript Ninja, semana 15, vídeo 03)"
aliases: ["JavaScript Ninja arguments", "JS Ninja objeto arguments", "03 - Objeto arguments"]
date_created: 2026-11-30
date_updated: 2026-12-01
source_count: 0
tags: [javascript, arguments, funcoes, parametros, array-like, identificadores, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objeto-arguments.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Objeto arguments (JavaScript Ninja, semana 15, vídeo 03)

## TL;DR

Terceiro e último vídeo da semana 15 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 5,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois de [[wiki/sources/javascript-ninja-o-objeto-this|o objeto this]]. Apresenta o [[wiki/concepts/arguments-javascript|arguments]], "um objeto array-like [...] parecido com o array", que "aparece implicitamente dentro de funções".

- **Existe sem ser declarado:** `myFunction` com `return arguments` e sem parâmetros devolve uma lista vazia; com argumentos, devolve todos ([[wiki/concepts/funcoes-javascript]]).
- **Acesso por índice, como array:** `arguments[0]` é o primeiro, `arguments[1]` o segundo; índice sem argumento dá `undefined`.
- **"Funciona como array, mas ele não é um array":** o porquê fica para depois ([[wiki/concepts/metodos-de-array-javascript]]).
- **Não nomeie um parâmetro `arguments`:** o parâmetro "vai virar local" e esconde o objeto; `arguments[1]` passa a dar `undefined`. Vale para "qualquer nome explícito de JavaScript" ([[wiki/concepts/identificadores-javascript]], [[wiki/concepts/escopo-javascript]]).
- Fecha a semana com o desafio 15 lançado.

## Key Claims

### O que é

- "O objeto arguments [...] é um objeto array-like, como a gente chama, porque ele é parecido com o array. Ele funciona como array, mas ele não é um array. E ele aparece implicitamente dentro de funções."
- `myFunction` sem parâmetros devolve `arguments`: "esse arguments eu não me declarei em lugar nenhum". Chamada sem argumentos, retorna uma lista vazia.
- "O arguments representa todos os argumentos passados para a função."

### Parâmetros e arguments

- Com um parâmetro e nenhum argumento, o parâmetro é `undefined`; passando 1, retorna o valor. Pedir um segundo parâmetro que não foi passado também dá `undefined`.
- Chamada com dois argumentos, `return arguments` mostra os dois.

### Acesso por índice

- "A gente consegue acessar ele [...] na mesma pegada de array": `arguments[0]` retorna "só o primeiro argumento"; `arguments[1]`, o segundo, porque "ele começa em um índice zero". Um terceiro que não foi passado dá `undefined`.
- Vantagens e uso "melhor" ficam "mais para frente".

### Não sobrescrever

- "Nunca nomeie o seu argumento aqui como arguments, porque senão [...] esse argumento vai virar local e vai acabar sobrescrevendo o arguments [...] que ele aparece implicitamente na função."
- Com o parâmetro chamado `arguments`, `return arguments` dá só 1, e `arguments[1]` dá `undefined`, "porque esse cara não é um array".
- "Nunca utilize o nome arguments, ou qualquer nome explícito de JavaScript. [...] Acho que vai gerar um erro."
- "Não utiliza os mesmos nomes de métodos e propriedades do JS."

### Fecho

- "O desafio da semana aqui já está lançado." Dúvidas por email ou issue.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `arguments`. As precisões vêm da MDN e da especificação, marcadas `[external]`. As demos foram reproduzidas no Node 22.23.

1. **Array-like = `length` e índices, sem métodos de array.** `[external]` Verificado: `typeof arguments` é `'object'`, `Array.isArray(arguments)` é `false`, e `arguments.map` lança `TypeError: a.map is not a function`. Para virar array: `Array.prototype.slice.call(arguments)` (era ES5) ou `Array.from(arguments)` (ES2015), ambos verificados ([[wiki/concepts/metodos-de-array-javascript]]).
2. **Hoje o substituto é o rest parameter.** `[external]` `function f(...args) {}` dá um array de verdade, com só os argumentos que sobram depois dos parâmetros nomeados. Arrow functions não têm `arguments` próprio; usam o da função de fora ou `...args` ([[wiki/concepts/arrow-functions]], [[wiki/concepts/desestruturacao-javascript]]).
3. **Nomear um parâmetro `arguments` não dá erro fora do modo estrito.** `[external]` Verificado: `function f(arguments) { return arguments }` com `f(1, 2)` devolve 1, como mostra a aula, sem erro. O "acho que vai gerar um erro" só se confirma em modo estrito, onde `arguments` (e `eval`) não podem ser nome de variável nem de parâmetro: `SyntaxError: Unexpected eval or arguments in strict mode` (verificado). Não é palavra reservada ([[wiki/concepts/identificadores-javascript]]).
4. **No modo não estrito, `arguments` e parâmetros são ligados.** `[external]` `function f(x) { arguments[0] = 99; return x }` devolve 99 sem `'use strict'` e 1 com ele (verificado). Mais um motivo para não escrever em `arguments`.
5. **"Não use nomes de métodos e propriedades do JS"** vale também para os globais do navegador: o `name` de [[wiki/sources/javascript-ninja-js-no-browser]] é o exemplo da semana ([[wiki/concepts/window-e-bom]]).
6. **Legenda.** Trocas principais: "os jovens pequeninos já"→JavaScript Ninja, "da Silva"→Daciuk, "argumentos"/"argumenta"/"argumentou"/"argumento" (o objeto)→arguments, "analítico"→array-like, "rei"/"Rei"/"Harry"/"arrebentar"→array, "aí filha"→IIFE, "mais fashion"/"uma infantil"→myFunction, "diferente"→undefined, "subscrevendo"→sobrescrevendo, "do ser humano"→da semana. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/funcoes-javascript]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/identificadores-javascript]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/desestruturacao-javascript]]
- [[wiki/concepts/this-javascript]]

## Open Questions

- **"Na última noite vi gente"**: provavelmente "na última aula a gente"; literal no raw.
- **"Uma formação aqui, que é minha IIFE"**: talvez "uma função"; literal.
- **"André falei correto"**, **"retornando e falei"**, **"argumentando que um retorno você não defende"**: provavelmente "undefined" nas três (média); literais.
- **"O sinal de [...] conflitos ali vazio"**, **"a Liga Etólia"**, **"uma receita"**, **"olhar para 22"**, **"Puxou a minha função de fantoche"**, **"foco mais na frente"**: ilegíveis; literais.
- **"Porque ele escreve o arguments"** e **"porque você escreveu ele"**: provavelmente "sobrescreve"/"sobrescreveu"; literais.
- **"Mandei um email [...] abro uma roda de comentários sobre uma enquete"**: provavelmente "mande um email, abra uma issue"; literal.
- O vídeo promete as "vantagens de utilizar" o `arguments` e o motivo de ele não ser array para mais tarde.
- O vídeo seguinte do curso, já na semana 16, é [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], onde o modo estrito confirma o erro que a aula intuiu.

## Raw quotes

- "ele funciona como array, mas ele não é um array"
- "nunca nomeie o seu argumento aqui como arguments"
- "não utiliza os mesmos nomes de métodos e propriedades do JS"
