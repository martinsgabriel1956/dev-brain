---
type: source
title: "Propriedades e métodos de funções, parte 2 (JavaScript Ninja, semana 22, vídeo 02)"
aliases: ["JavaScript Ninja call com argumentos e apply", "JS Ninja propriedades de funções parte 2", "02 - Propriedades e métodos de funções - parte 2"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, funcoes, call, apply, this, null, array-like, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Propriedades e métodos de funções, parte 2 (JavaScript Ninja, semana 22, vídeo 02)

## TL;DR

Segundo vídeo da semana 22 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Continua o [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1|vídeo 01]] e completa o par [[wiki/concepts/call-e-apply-javascript]].

- **Argumentos no `call`:** "o primeiro parâmetro vai ser o this, e os outros parâmetros vão ser os outros argumentos". `myFunction.call(obj2, 'a', 'b', 'c', 'd')` mostra `Silva` e os quatro; os que faltam ficam `undefined`.
- **`null` como this:** "quando você não quer passar this, você pode passar null"; a aula diz que então "a própria função" vira o `this` (errado, ver Precisão 1).
- **O problema:** um array `[1, 2, 3]` vindo "de algum outro lugar" passado ao `call` cai inteiro no `a`; `b`, `c` e `d` ficam `undefined`.
- **`apply`:** "da mesma forma que a gente tem o call, a gente tem um método chamado apply". Recebe dois argumentos: o `this` e "um array, ou um array-like, de argumentos", e "cada item do array" vira um parâmetro ([[wiki/concepts/array-like-javascript]]). "Funciona exatamente igual o call."
- O próximo vídeo promete "os outros usos interessantes do call e do apply".

## Key Claims

### Argumentos no call

- "Além de você conseguir passar o this, você também consegue passar argumentos para a função", "com a diferença de que o primeiro parâmetro vai ser o this".
- `myFunction(a, b, c, d)` loga `this.lastName` e os parâmetros. Sozinha, "não existe a propriedade lastName"; com `call(obj)`, `Daciuk`; com `call(obj2)`, "o this agora é uma referência ao objeto 2".
- "Exatamente como invocação de uma função, com a diferença de que você está utilizando o método call." Sem o quarto, "isso aqui é o d, vai ser undefined".

### null como this

- "Se você não precisar do this [...] você pode passar com o null, ou você pode passar como objeto vazio."
- O null "não é o objeto, mas ele representa o objeto por causa de um bug, como a gente já viu" ([[wiki/concepts/typeof-javascript]]).
- "Quando você passar o null aqui, o this vai ser null lá no teu método", e na sequência: "a própria função vai sendo this [...] não vai ter mudança nenhuma".

### apply

- Um array de argumentos "veio lá de algum outro lugar qualquer. Como que eu vou quebrar ele para passar parâmetros aqui?" Com `call`, o array vira o `a` e "os outros três parâmetros [...] como undefined".
- "A gente tem um método chamado apply, e ele serve exatamente para isso." "Com o apply, eu consigo passar um array, ou um array-like, de argumentos [...] cada item do array vai ser quebrado."
- `myFunction.apply(obj2, [1, 2, 3, 4])` dá o mesmo que `myFunction.call(obj2, 1, 2, 3, 4)`. "Você só passa dois: o primeiro vai ser o objeto que vai ser o this, e o segundo vai ser um array de itens."
- "É algo que a gente vai utilizar bastante."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `call`/`apply`. Precisões `[external]` pela MDN, demos no Node 22.23.

1. **`null` não vira "a própria função".** Fora do modo estrito, `null` e `undefined` no `call`/`apply` viram o objeto global (verificado: `sloppy.call(null) === globalThis`); no estrito, o `this` fica `null` mesmo (verificado). A função nunca é o próprio `this` ([MDN, Function.prototype.call](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call)). As duas frases da aula se contradizem; a primeira ("vai ser null") é a do modo estrito, que o curso usa ([[wiki/concepts/modo-estrito-javascript]]).
2. **Array-like no `apply` funciona.** Verificado: `fn.apply(null, { length: 2, 0: 'x', 1: 'y' })` passa `'x'` e `'y'`. Desde o ES5 qualquer array-like vale, não só array e `arguments`.
3. **Hoje, spread.** `fn(...arr)` e `fn.call(obj, ...arr)` (ES2015) fazem o que o `apply` fazia `[external]`. O `apply` com array grande ainda pode estourar o limite de argumentos do motor (dezenas de milhares).
4. **`typeof null === 'object'`** é o "bug" citado: decisão da primeira implementação, nunca corrigida ([[wiki/concepts/typeof-javascript]]).
5. **Legenda.** Trocas principais: "disco"/"diz"/"dia"/"disse"/"disso"/"dízimo"/"aviso"→this, "qual"/"COL"/"Cole"/"Paul"/"código"/"combo"→call, "pai"/"app"/"a Play"/"apoio"/"aplicativo"/"Acquario"→apply, "nu"/"menu"/"no app"→null, "rei"/"rede"/"Harry"/"Haiti"/"encerrei"/"uma lei"→array, "rei livre"→array-like, "lance"/"cinema"/"eles se unem"→lastName, "banho"→bug, "definido"/"definir"/"na mídia definida"→undefined. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/call-e-apply-javascript]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/array-like-javascript]]
- [[wiki/concepts/funcoes-javascript]]
- [[wiki/concepts/typeof-javascript]]
- [[wiki/concepts/modo-estrito-javascript]]

## Open Questions

- **"console.log no this"** (legenda: "conselho o ponto de ordem no disco"), **"lastName desse cara"** (legenda: "e nem me deu esse cara"), **"invoquei a função myFunction"** (legenda: "bloqueia a função uma no chão"), **"a, b, c, d"** (legenda: "Abel saiu D"), **"o lastName pra mim"** (legenda: "o Flash nenhum pra mim"), **"vai ser o this"** (legenda: "venceu o disco"), **"esses parâmetros"** (legenda: "isso para muitos"), **"o que vai acontecer"** (legenda: "o pico vai acontecer"): média.
- **"a minha frente"**, **"posso passar só de tênis para mim"**, **"Você é o fato de utilizar a chamada"**, **"ler nem máquina de cinema"**, **"o pra precisar passar null, passo em que o próprio"**, **"fechar mal o call"**, **"eu tinha que os meus quatro parâmetros"**, **"que eu nem o this, no caso, nem"**, **"com uma definição da política"**, **"um array com a rainha"**, **"me apresentar esses parâmetros"**, **"para o que consegue passar"**, **"estava em um erro"**, **"como uma..."**, **"de itens que passa no array"**: literais.

## Raw quotes

- "o primeiro parâmetro é sempre o this quando você usa o call"
- "você só passa dois"
- "ele funciona exatamente como call"
