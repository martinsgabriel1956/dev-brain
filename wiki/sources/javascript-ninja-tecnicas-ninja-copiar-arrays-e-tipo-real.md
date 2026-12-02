---
type: source
title: "Técnicas ninja: copiar arrays e o tipo real com toString.call (JavaScript Ninja, semana 27, vídeo 02)"
aliases: ["JS Ninja copiar array", "JS Ninja Object.prototype.toString.call", "JS Ninja isArray isFunction", "02 - Técnicas Ninja"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, arrays, slice, map, array-like, nodelist, call, object-prototype-tostring, typeof, type-checking, referencia, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Técnicas ninja: copiar arrays e o tipo real com toString.call (JavaScript Ninja, semana 27, vídeo 02)

## TL;DR

Segundo vídeo da semana 27 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 14 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Duas "técnicas ninja" para "algumas maracutaias no JavaScript".

- **Copiar array:** `arr2 = arr` não copia, só aponta para o mesmo array ([[wiki/concepts/valor-e-referencia-javascript]]). `arr.map(function(item) { return item; })` copia, mas pede uma função; `arr.slice()` (ou `slice(0)`) copia "utilizando somente slice".
- **`slice(início, fim)`:** o fim não entra; sem o segundo argumento vai até o final ([[wiki/concepts/metodos-de-array-javascript]]).
- **Copiar um array-like:** `Array.prototype.slice.call(divs)` transforma a NodeList do `querySelectorAll` em array novo ([[wiki/concepts/array-like-javascript]], [[wiki/concepts/call-e-apply-javascript]]).
- **Tipo real:** `typeof` serve "somente para tipos primitivos"; para objeto, `Object.prototype.toString.call(x)` dá `[object Array]`, `[object Function]`, `[object Arguments]`… "a maneira mais segura" de saber o tipo ([[wiki/concepts/object-prototype-tostring-javascript]]).
- **Helpers:** `isArray`, `isFunction`, `isObject`, `isNumber` comparando o retorno com a string do tipo.

## Key Claims

### Copiar array

- `arr2 = arr`: "os dois arrays vão ser iguais e não vão ser uma cópia do outro [...] retornou true quando eu verifiquei o arr igual a arr2, porque a gente já viu que objetos são passados por referência."
- "A gente simplesmente faz uma referência de um array para o outro. A gente não faz uma cópia real."
- Com `map` retornando o próprio item, "os arrays já vão ser diferentes [...] eles não apontam para o mesmo lugar", mas "com o map você precisa de pelo menos [...] uma função aqui".
- `slice`: "vai selecionar uma parte do array para a gente"; "ele não me traz o último índice"; "Se você não passar o segundo parâmetro, ele pega a partir dali [...] até o final"; "usando slice sem parâmetro, ou com o zero, eu faço uma cópia do array."

### Array-like

- "E se não for o array? Por exemplo, se for um elemento do DOM": `var divs = document.querySelectorAll('div')`; `var divsCopy = Array.prototype.slice.call(divs)`.
- No console, `divs === divsCopy` é falso: "Elas não são iguais, ou seja, uma cópia que eu tenho."
- "Se não for um array de forma regular, é que você pode usar o método slice com Array.prototype, usar o call para passar quem é o this, e fazer a cópia." "Uma forma de você fazer cópia de array utilizando uma única linha de código."

### O tipo real

- O `toString` de cada tipo tem "algumas peculiaridades": `[1,2,3].toString()` dá a string `"1,2,3"`; `{ prop1: 2 }.toString()` dá `[object Object]`, "que parece que não tem muito uso".
- "Quando você consegue utilizar o prototype, o call aqui [...] você consegue passar o this para esse método. Então você consegue passar outros tipos de objetos pra esse cara": `Object.prototype.toString.call(arr)` dá `[object Array]`.
- "Lembra daquela dica que eu dei algumas aulas atrás, que o typeof [...] deve ser utilizado somente para tipos primitivos do JavaScript. Então number, string, boolean." Array e objeto dão `object` no `typeof`; "não tem como saber".
- Uma função dá `[object Function]`; `arguments`, dentro da função, dá `[object Arguments]`.
- "Essa, hoje, podemos dizer que [é] a maneira mais segura de você pegar um tipo de objeto [em] JavaScript."

### Funções is*

- "Você consegue criar uma função [...] isFunction", `isArray`, `isObject` (compara com `[object Object]`), `isNumber`: cada uma devolve `Object.prototype.toString.call(obj) === '[object Tipo]'`.
- `isFunction(function(){})` dá `true`; com um número, `false`.
- "A gente pode fazer uma função para cada tipo e chamar essa função quando a gente quiser testar os tipos exatos dos nossos objetos."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para `slice`, array-like ou `Object.prototype.toString`. Precisões `[external]` pela especificação ECMAScript e pela MDN, sem fetch. Verificado no Node 22: `arr === arr2` true; `arr.map(x => x) === arr` false; `[1,2,3,4,5].slice(2, 4)` `[3, 4]`; `slice(2)` `[3, 4, 5]`; `slice(0) === arr` false; `Array.prototype.slice.call({length: 2, 0: 'a', 1: 'b'})` `['a', 'b']`; `toString.call` deu `[object Array]`, `[object Object]`, `[object Function]`, `[object Null]`, `[object Undefined]`, `[object Number]`, `[object String]`, `[object Date]`, `[object RegExp]` e `[object Arguments]`; `NaN` deu `[object Number]`.

1. **A cópia é rasa.** `slice`, `map` e o spread copiam o array, não o que está dentro. Verificado: `[[1]].slice()[0] === original[0]` é true; com `structuredClone`, false ([[wiki/concepts/valor-e-referencia-javascript]]).
2. **Hoje, `Array.from(x)` ou `[...x]`.** `[external]` São os jeitos ES2015 de copiar array e array-like; `Array.prototype.slice.call` é o idioma ES5 ([[wiki/concepts/array-like-javascript]]). A NodeList do `querySelectorAll` já tem `forEach`, mas não `map`/`filter` ([[wiki/concepts/htmlcollection-e-nodelist]]).
3. **"A maneira mais segura" tem um furo desde o ES2015.** `[external]` O `toString` lê `Symbol.toStringTag`, que qualquer objeto pode definir. Verificado: uma classe com `get [Symbol.toStringTag]() { return 'Fake' }` dá `[object Fake]`, e um array com essa propriedade deu `[object Nope]`. Para arrays, `Array.isArray(x)` (ES5) é o teste certo e não se engana. Para funções, `typeof x === 'function'` basta: é a exceção do `typeof` entre objetos ([[wiki/concepts/typeof-javascript]]).
4. **`[object Number]` não diz que o número é válido.** `NaN` também dá `[object Number]`; um `isNumber` por essa via aceita `NaN` (`Number.isNaN`/`Number.isFinite` completam).
5. **`typeof` não é "somente para primitivos".** Além de `number`, `string` e `boolean`, ele distingue `undefined`, `symbol`, `bigint` e `function`; o buraco são `null` e os objetos ([[wiki/concepts/typeof-javascript]], [[wiki/concepts/tipos-primitivos-javascript]]).
6. **Números do slice.** A legenda trouxe "do 22 até o 23", "do 22 até 25", "só tem 24" e "a partir do 21, que é o 2", com o array `1, 2, 3, 4, 5`. Os números ficaram literais no raw; pelo contexto (índices 0 a 4, "a partir do 2", "ele não pega o 4") o dois inicial parece repetição da legenda.
7. **Legenda.** Trocas principais: "Harry"/"a raiz"/"reis"/"Rei"→array(s); "Harry dois"/"Rei 2"/"a L2"→arr2; "Tio Rei"→o arr; "Slide"/"visuais"/"o Islã"→slice; "um metro"/"faça mal"→map; "fantasia"/"infantil"/"fase em que"→function; "Aí Prototype ponto esse ponto. Qual"→Array.prototype.slice.call; "cola"→call; "disco"/"diz"→this; "testemunho"/"distingue"→toString; "tipo off"/"em pior"/"teclado"→typeof; "não estilingue barulhenta"→number, string, boolean; "Isaac Rey"→isArray; "foi no chão"→isFunction; "detonar a tropa"→retornar true; "divide o cofre"→divsCopy. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/object-prototype-tostring-javascript]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/array-like-javascript]]
- [[wiki/concepts/htmlcollection-e-nodelist]]
- [[wiki/concepts/call-e-apply-javascript]]
- [[wiki/concepts/typeof-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/prototipos-javascript]]

## Open Questions

- **"no JavaScript"** (legenda: "no livro escrito"), **"arr2 = arr"** (legenda: "Harry dois GO"), **"o arr igual a arr2"** (legenda: "Tio Rei igual a Rei 2"), **"utilizar o arr.map"** (legenda: "o Harry Potter"), **"o método do map"** (legenda: "o Metro do metro"), **"todos os índices"** (legenda: "todos os dias", duas vezes), **"ele não pega o 4"** (legenda: "não perde 4"), **"várias divs"** (legenda: "vários vídeos"), **"document.querySelectorAll, div"** (legenda: "tal como a ponte com ela. Alex Paul diz"), **"var divsCopy"** (legenda: "Lá vai digo qual filho"), **"passo divs"** (legenda: "Quem disse"), **"console.log divsCopy"** (legenda: "FORA O ponto logo divide o cofre"), **"Ou seja, se você consegue utilizar slice"** (legenda: "ou sei lá se [...] se falou"), **"quem é o this"** (legenda: "quem eu disse"), **"Você dá um console.log"** (legenda: "leva um console apontou logo"), **"no formato de string"** (legenda: "de você para depois brigar"), **"o call aqui"** (legenda: "Olhe aqui"), **"Object.prototype.toString.call"** (legenda: "Object Font Prototype que o Big Bang do qual" e "do objeto ponto para o ponto de vista do vídeo ponto qual"), **"typeof arr, o que é que"** (legenda: "Pior off Harry Potter é que"), **"que seja array, function"** (legenda: "que só a Rui Falcão"), **"o tipo [...] é function"** (legenda: "é o chão"), **"[em] JavaScript é usando"** (legenda: "escrito está usando"), **"se é um array"** (legenda: "uma região"), **"se o obj for igual object Object"** (legenda: "Esse hobby foi igual objetos objetos"), **"Ele retorna true. Se eu passar"** (legenda: "ele retorna no seu passado"), **"isNumber"** (legenda: "Isso não"): média.
- **"Harry pode ser infantil"** (function?), **"um chaveiro... 17"**, **"São 12 jogos que entre um e adivinhem [...] divina também"**, **"dessa decisão"**, **"a propriedade do objeto, de .prototype."**, **"Boqueirão aqui"**, **"ele é o rei do objeto"**, **"objeto do tipo achei que uma fonte, como, por exemplo, puxou o efeito"**, **"você vai dar um detalhe: Rei.prototype.toString.call"**, **"uma foto, estou preparando"**, **"se o leitor é esse aqui"**, **"uma função fantoche"**, **"o bilhete até o segundo"**, **"que eu posso vivenciam isso"**, **"Se for para não ver isso aqui"**, **"Dessa bola"**: literais.

## Raw quotes

- "A gente não faz uma cópia real; na verdade, pode ser uma referência."
- "Usando slice sem parâmetro, ou com o zero, eu faço uma cópia do array."
- "Essa, hoje, podemos dizer que [é] a maneira mais segura de você pegar um tipo de objeto [em] JavaScript."
