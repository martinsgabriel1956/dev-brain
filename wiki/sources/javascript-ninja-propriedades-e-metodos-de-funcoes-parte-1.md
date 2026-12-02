---
type: source
title: "Propriedades e métodos de funções, parte 1 (JavaScript Ninja, semana 22, vídeo 01)"
aliases: ["JavaScript Ninja length, toString e call", "JS Ninja propriedades de funções parte 1", "01 - Propriedades e métodos de funções - parte 1"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, funcoes, function-length, function-name, tostring, call, this, funcao-construtora, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Propriedades e métodos de funções, parte 1 (JavaScript Ninja, semana 22, vídeo 01)

## TL;DR

Primeiro vídeo da semana 22 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois da revisão do desafio 21. Abre um bloco sobre funções como objetos ([[wiki/concepts/funcoes-javascript]]).

- **`length`:** conta "a quantidade de parâmetros que essa função pode receber"; `myFunction(a, b, c)` dá 3, com um quarto parâmetro dá 4. Serve para "validar [...] pela quantidade de parâmetros".
- **`name`:** já visto; em função anônima, vazio.
- **`toString`:** cada tipo de objeto tem o seu. Array vira os itens "separados por vírgula", objeto vira `[object Object]` ("vai ter um uso bem interessante daqui para frente"), e função devolve o próprio código, "inclusive com os parâmetros".
- **`call`:** "a tradução de call significa chamar". `myFunction.call()` é o mesmo que `myFunction()`; a graça é o primeiro argumento, que vira o `this` ([[wiki/concepts/call-e-apply-javascript]], [[wiki/concepts/this-javascript]]). Sem ele, `this.lastName` falha; com `myFunction.call(obj)` mostra `Daciuk`, com `obj2`, `Silva`.
- No meio, retoma o `new` ([[wiki/concepts/funcao-construtora-javascript]]): com `new` o `this` é o objeto novo; chamada simples, não.

## Key Claims

### length e name

- "A gente sabe que funções têm uma propriedade name, e essa propriedade name retorna para a gente [...] o nome da função"; "se a gente usa a função como uma função anônima", ela vem vazia (a legenda corta o fim).
- "Uma propriedade de função chamada length [...] conta a quantidade de parâmetros que essa função pode receber." `console.log(myFunction.length)` com `a, b, c`: "o valor retornado é de três"; um parâmetro a mais, "até quatro parâmetros".
- Uso: "em algum momento você precisará validar o nome de uma função pela quantidade de parâmetros que está sendo passada".

### toString

- "Todos os objetos JavaScript, eles têm uma propriedade chamada toString, e para cada tipo de objeto o toString funciona de uma forma diferente."
- Array: "o array é convertido para string. Todos os itens [...] são separados por vírgula."
- Objeto: "ele retorna para a gente um colchetes aqui dizendo que ele é um objeto do tipo objeto". "Por enquanto [...] não vai ter uso quase nenhum pra gente."
- Função, acessada sem invocar ("eu tenho acesso sem invocar"): "a função é mostrada literalmente para a gente. Ele converte toda a função em uma string"; com um retorno no corpo, "isso aqui vai ser trazido para mim também".

### call

- "Ele vai invocar a função para mim." Sem argumento, "eu invocar a função só com os parênteses é o mesmo que eu chamar o método call."
- "Eu posso passar um this para essa função. Ou seja, eu posso dizer quem é o this daquela função."
- Revisão do `new`: "quando você usa o new, você cria um novo objeto, que é aquele this"; sem `new`, "o this dentro da função, ele é igual ao window, ou ao objeto global".
- Demo: `myFunction` loga `this.lastName`; chamada pura dá erro, "porque o this aqui representa o window". Com um objeto `{ lastName: 'Daciuk' }` como primeiro argumento do `call`, "esse objeto vai ser o this da função [...] é como se eu chamasse aqui o obj.lastName". Com `obj2` (`lastName: 'Silva'`), "ele já mostrou Silva".
- "É algo que vai utilizar bastante."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `Function.prototype` nem para `call`. As precisões vêm da MDN e da especificação, marcadas `[external]`. Demos no Node 22.23.

1. **`length` não conta tudo.** Verificado: `(function (a, b = 1, ...r) {}).length` dá `1`. Para no primeiro parâmetro com valor padrão e ignora o rest `[external]` ([MDN, Function.length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length)). Validar chamada por `length` é frágil; quem chama pode passar mais ou menos argumentos ([[wiki/concepts/arguments-javascript]]).
2. **`name` de anônima nem sempre é vazio.** `var f = function () {}` ganha `f.name === 'f'` por inferência (ES2015) `[external]`. Vazio só na expressão solta, como `(function () {}).name` (verificado).
3. **"Tipo objeto"** é `[object Object]`, a marca interna. `Object.prototype.toString.call([])` dá `[object Array]` e `.call(null)` dá `[object Null]` (verificado). É o "uso interessante" prometido: checar tipo, com `call` ([[wiki/concepts/typeof-javascript]]).
4. **`toString` de função** devolve o texto-fonte exato, com comentários e espaços, desde o ES2019 `[external]`. Função nativa mostra `[native code]`.
5. **O erro sem `call`.** O curso escreve dentro de IIFE com `'use strict'` ([[wiki/concepts/modo-estrito-javascript]]): ali o `this` da chamada simples é `undefined`, e a mensagem é "Cannot read properties of undefined (reading 'lastName')" (verificado). "Representa o window" vale fora do modo estrito, onde `this.lastName` daria `undefined`, sem erro. No navegador, `window.name` existe (é o nome da janela), então "não tenho uma propriedade name no objeto global" é falso para `name`.
6. **`call` com primitivo:** fora do modo estrito, `fn.call(5)` embrulha o número num `Number` (verificado: `typeof this` é `object`); no estrito fica `5` ([[wiki/concepts/wrapper-objects-javascript]]).
7. **Legenda.** Trocas principais: "lei"/"leis"/"lei filho"/"é lei"→length, "nem me"/"na Emily"→name, "The West Wing"/"tio Wing"/"Tio Rei"/"swing"/"de phishing"/"medida útil"/"é útil"→toString, "Raul"/"qual"/"metro no colo"/"copo"→call, "disco"/"diz"/"disse"/"dia"/"disso"→this, "mais infantil"/"alma infantil"/"mais famoso"→myFunction, "Protocolo"→.call, "lesionei me"/"da mídia"→lastName, "da Silva"→Daciuk, "Unio"/"uniu"/"iOS"→new, "infinidade"/"disco" (no fim do toString)→string. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/funcoes-javascript]]
- [[wiki/concepts/call-e-apply-javascript]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/funcao-construtora-javascript]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/typeof-javascript]]
- [[wiki/concepts/modo-estrito-javascript]]

## Open Questions

- **"string"** no fim do `toString` (legenda: "infinidade", "disco"), **"lastName de undefined"** (legenda: "lê lo na mídia diferente"), **"lastName"** (legenda: "da mídia"), **"myFunction.call"** (legenda: "mais famoso Protocolo"), **"new"** (legenda: "iOS"), **"criei"** (legenda: "queria"), **"sem o new"** (legenda: "sempre uniu"), **"referenciar"** (legenda: "sim diferenciar"), **"obj.lastName"** (legenda: "BJ outro lance"): média.
- **"como mais"**, **"o que funciona com o uso da raiz"** (talvez "o que o length faz com os arrays"), **"alvejado por obj"**, **"o meu iPhone. Sim, vou cantar"**, **"o mais só o nome dela, ser invocado"**, **"quando o método utiliza o índice"**, **"colocar no interior"**, **"só falamos sobre"**, **"mas falando ok"**, **"vou dar um retorno desse ponto"** (talvez `this.lastName`), **"nem falha"**, **"a gente usou e usa esse tuíte"** (talvez "use strict"), **"var mas nem me igual infantil"**, **"o mínimo igual"**, **"uma ideia"**, **"no do na Hibiki"**, **"uma Enemy"**, **"manda em mim"**, **"no principado"**, **"por uma folha de chão"** (talvez "pro myFunction.call"): literais.
- O vídeo 02 continua com argumentos no `call` e o `apply`.

## Raw quotes

- "a tradução de call significa chamar"
- "eu posso dizer quem é o this daquela função"
- "a função é mostrada literalmente para a gente"
