---
type: concept
title: "Callback (JavaScript)"
aliases: ["callback", "função de callback", "callback hell", "error-first callback"]
date_created: 2026-11-16
date_updated: 2026-12-02
source_count: 26
tags: [javascript, nodejs, assincrono, funcoes, lang-dynamic]
skill: lang-dynamic
status: stub
---

# Callback (JavaScript)

Uma função passada como argumento para outra, que a chama depois, quando a operação termina. No Node, o padrão clássico é o *error-first*: `(err, resultado) => { if (err) ... }`.

O event loop executa o callback quando a operação de I/O termina, e o resto do programa não espera. Ver [[wiki/concepts/event-loop-performance-js]].

Callbacks aninhados viram o *callback hell*. [[wiki/concepts/promise-javascript|Promises]] e `async/await` resolvem a mesma necessidade com fluxo linear. Ver [[wiki/concepts/funcoes-javascript]].

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] explica com o pacote `sqlite3`: o callback é "chame de volta", e tem duas características:
- é "uma função passada como parâmetro";
- é chamada "depois de um certo tempo", porque "a sua aplicação não pode ficar travada 10 segundos esperando isso cadastrar no banco de dados".

**Analogia:** você pede uma cor ao vendedor e continua olhando roupas até ele voltar do depósito.

O que ele mostra no código:
- **Passagem por referência:** passa `afterInsertData` sem `()`, porque "se eu coloco assim [com parênteses], eu já estou imediatamente executando ela".
- **Erro:** trata o `err` com `return console.log(err)`.
- **Escopo:** o `res.render` vai para dentro do callback, porque `rows` só existe ali.
- **`this`:** dentro do callback, `this` é o `Statement`, com `lastID`. Por isso ele usa `function` e não arrow function, que não tem `this` próprio.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: `onClick={() => handleSelectItem(item.id)}`, porque passar `handleSelectItem(item.id)` "está executando a função, ele não está passando a função como referência".

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], o `filename` do Multer recebe `callback(error, filename)`, o padrão error-first, com `null` quando não há erro.

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], o `then(execute)` recebe a função pelo nome, sem executá-la, e a chama quando o banco termina de abrir. Encadear `then` dentro de `then` vira "uma bagunça", e por isso a aula passa a [[wiki/concepts/async-await]]. A NLW #1 fazia o mesmo com callbacks do `sqlite3`.

## No JStack, aula 01

Em [[wiki/sources/jstack-como-funciona-o-nodejs]], callback é "ligue de volta": "depois que isso aqui terminar de executar, você me liga de volta e me passa esses dados". O slide usa o padrão error-first `function callback(err, data)`. O callback espera na *callback queue* até o [[wiki/concepts/event-loop-performance-js|event loop]] achar a call stack vazia.

## No JStack, aula 04

Em [[wiki/sources/jstack-criando-o-servidor-http]], dois callbacks: o do `createServer`, chamado a cada requisição com `(request, response)`, e o do `listen`, chamado uma vez quando o servidor está de pé.

Em [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]], as arrow functions são apresentadas como a sintaxe que os frameworks usam o tempo todo; o uso típico delas é justamente como callback ([[wiki/concepts/arrow-functions]]).

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], callback é "uma função genérica que você simplesmente pode colocar o que você quiser", passada como segundo argumento do `addEventListener` e como argumento do `forEach` e do `map`. O resumo da aula diz que o `forEach` "devolve uma função de callback"; ele recebe uma e devolve `undefined`.

## No JStack, aula 06

Em [[wiki/sources/jstack-controller-de-usuarios-e-sistema-de-rotas]], `handler: UserController.listUsers` guarda a função sem chamá-la ("eu não estou executando a função [...] só estou passando a referência"); o `index.js` a chama depois com `route.handler(request, response)`. Com métodos de classe, a referência solta perde o `this`.

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], a "boa prática" é declarar o callback à parte e passar só o nome: "deixar o nome da função como referência e aí quando clica, ele busca o nome da função". Isso também permite `removeEventListener` com a mesma referência.

Em [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]], a lista de ferramentas do assíncrono (AJAX, Axios, Promises, Fetch, async/await) deixa de fora o callback, que é o mecanismo mais antigo e que o curso já usou em `addEventListener` e `forEach` ([[wiki/concepts/javascript-assincrono]]).

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], `XHR.onreadystatechange = function () {...}` é um callback de evento: "verificar quando o estado mudar, e aí eu vou lá e disparo uma função" ([[wiki/concepts/xmlhttprequest]]).

Em [[wiki/sources/frontpush-promises-resolve-reject-then-catch]], `resolve` e `reject` "parecem uma variável, mas também [são] uma função": são callbacks que o `Promise` cria e passa ao executor. A aula os descreve como "uma função que declara outra função", mas eles só são chamados, não declarados pelo usuário.

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], "o event passa aqui automático, porque é uma função de callback": por isso dá para desestruturá-lo direto no parâmetro do handler.

## No JavaScript Ninja, semana 8, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]], a regra de nomear funções para facilitar o debug. `[external]` É no callback que ela mais pesa hoje: a anônima passada direto (`arr.map(function () {...})`) não tem de onde herdar nome e aparece sem nome no stack trace; `function cb() {...}` aparece como `at cb` (verificado no Node 22).

## No JavaScript Ninja, semana 8, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]], o fecho anuncia o vídeo seguinte: "como a gente consegue passar objetos por parâmetros, [a] gente também consegue fazer com funções". `[external]` Juntos, os dois vídeos dão `[1, 2, 3].map(adder(10))`: a função curried pré-configurada vira callback ([[wiki/concepts/currying]]).

## No JavaScript Ninja, semana 8, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]], `function showFunction(fn) { return fn(); }` recebe a função "como um parâmetro normal" e a invoca. Dois formatos: criar a função antes e passá-la pelo nome, "sem invocar", ou passar "direto aqui no parâmetro" uma anônima. A aula não usa a palavra callback. `[external]` `showFunction(fn())` passa o resultado e estoura com `TypeError: fn is not a function` (verificado no Node 22). Ver [[wiki/concepts/funcao-de-ordem-superior]].

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], o callback do `forEach` recebe "o item do array", "o índice" e "o próprio array", e os parâmetros não usados podem ficar de fora ("JavaScript [...] vai simplesmente ignorar os outros"). No `every` e no `some`, o retorno do callback decide o resultado e é lido como truthy (verificado).

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], o callback de `map` e `filter` recebe "os mesmos parâmetros" do `forEach` (item, índice, array). No `map`, o retorno vira o item novo; no `filter`, decide se o item fica.

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]], o callback de `reduce` muda a ordem dos parâmetros: primeiro o acumulado, depois o valor atual, o índice e o array.

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], o `replace` recebe uma função que é chamada uma vez por match, e o retorno dela vira a substituição. Com `/(\w)(\w)/g`, a função intercala maiúscula e minúscula sem loop ([[wiki/concepts/grupo-de-captura-regex]]). `[external]` Sem `return`, cada match vira `'undefined'`.

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], o segundo parâmetro do `addEventListener` é "uma função de callback, que vai ser executada quando eu clicar". A "função de callback de evento" recebe o objeto de evento, com o nome que se quiser (`event`, `evt`) ([[wiki/concepts/event-listener-javascript]]).

## No JavaScript Ninja, semana 21, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-sync-vs-async]], "callback, que significa um retorno. Uma função de retorno": a função passada ao `addEventListener` é lançada na thread principal quando o evento acontece, "não exatamente na hora em que ela estava declarada". `call back` é "chamar de volta"; e callback não é sinônimo de assíncrono (os de `forEach` e `map`, das semanas 13 e 14, rodam na hora).

## No JavaScript Ninja, semana 21, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout]], o primeiro parâmetro de `setTimeout` e `setInterval` é "uma função de callback que vai ser executada". No `setTimeout` recursivo, a função passa a si mesma pelo nome (`setTimeout(timer, 1000)`); a primeira tentativa da aula chama a função errada, o tropeço clássico de passar a execução em vez da referência.

## No JavaScript Ninja, semana 25 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], o callback é passado ao `addEventListener` "sem executar, para que, quando ocorreu o evento nesse elemento [...] ela vai executar", e a função `on(element, event, callback)` repassa o callback recebido. Em [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]], a recomendação é o callback nomeado e externo, "ao invés de passar direto uma função anônima", para poder removê-lo depois.

## Key sources

- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: callbacks do sqlite3 (run/all), error-first, referência x execução, `this` x arrow
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: referência x execução no onClick do React
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: callback error-first do Multer
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: then com função nomeada, rumo ao await
- [[wiki/sources/jstack-como-funciona-o-nodejs]]: "ligue de volta"; callback queue e event loop
- [[wiki/sources/jstack-criando-o-servidor-http]]: callbacks do createServer e do listen
- [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]]: FrontPUSH, JavaScript aula 04: arrow functions como sintaxe de callback
- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: callback no addEventListener, forEach e map
- [[wiki/sources/jstack-controller-de-usuarios-e-sistema-de-rotas]]: handler guardado como referência
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: callback nomeado por referência
- [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]]: FrontPUSH, JavaScript aula 12: o callback fora da lista do assíncrono
- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: onreadystatechange como callback
- [[wiki/sources/frontpush-promises-resolve-reject-then-catch]]: FrontPUSH, JavaScript aula 15: resolve/reject como callbacks prontos
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: o event chega no callback
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: JavaScript Ninja, semana 8, vídeo 01: callbacks anônimos saem sem nome no stack trace
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: JavaScript Ninja, semana 8, vídeo 03: anuncia função como parâmetro
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: JavaScript Ninja, semana 8, vídeo 04: showFunction(fn); passar pelo nome ou anônima direto
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: callback de forEach, every e some
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: retorno do callback em map e filter
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: callback de reduce com acumulador
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: função como argumento do replace
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: callback de evento no addEventListener
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: "função de retorno" executada depois, pelo event loop
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: callback de setTimeout e setInterval; função que se reagenda pelo nome
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: callback repassado pela função on
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: callback nomeado para poder remover
