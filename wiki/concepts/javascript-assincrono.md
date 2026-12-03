---
type: concept
title: "JavaScript assíncrono"
aliases: ["JS assíncrono", "assincronia em JavaScript", "síncrono vs assíncrono", "código não bloqueante"]
date_created: 2026-11-16
date_updated: 2026-12-03
source_count: 11
tags: [javascript, assincrono, sincrono, event-loop, callback, promise, async-await, nao-bloqueante, lang-dynamic]
skill: lang-dynamic
status: stub
---

# JavaScript assíncrono

Código **síncrono** roda linha a linha, e cada linha espera a anterior terminar. Código **assíncrono** começa uma operação demorada (rede, timer, disco, evento) e segue em frente; o resultado chega depois, por um callback, uma Promise ou um `await`.

## Como funciona (uma thread, várias filas)

`[skill: lang-dynamic]` (`nodejs-core.md`) e `[external]` (MDN):

- O motor executa o código JavaScript numa **única thread**, com uma pilha de chamadas.
- As operações demoradas ficam com o **ambiente**: Web APIs no navegador (`fetch`, `setTimeout`, eventos do DOM) e libuv no Node (I/O, timers).
- Quando terminam, o callback vai para uma fila. O [[wiki/concepts/event-loop-performance-js|event loop]] o executa quando a pilha esvazia.
- **Microtasks** (Promises, `queueMicrotask`) rodam antes das **macrotasks** (`setTimeout`, I/O). No Node: `nextTick → promise → timeout → immediate`.
- É [[wiki/concepts/concorrencia|concorrência]], não [[wiki/concepts/paralelismo|paralelismo]]: duas funções JS não rodam ao mesmo tempo na mesma thread. Trabalho pesado de CPU (um `JSON.parse` enorme) bloqueia tudo; para paralelo real há Web Workers e `worker_threads`.

## Evolução das ferramentas

1. [[wiki/concepts/callback-javascript|Callback]]: a função passada para rodar depois (`addEventListener`, `setTimeout`, o error-first do Node). Encadeados, viram o *callback hell*.
2. [[wiki/concepts/ajax|AJAX]] / `XMLHttpRequest`: requisição sem recarregar a página, com callbacks de evento.
3. [[wiki/concepts/promise-javascript|Promise]] (ES2015): um objeto que representa o resultado futuro; `then`/`catch` encadeados, `Promise.all` para tarefas independentes.
4. [[wiki/concepts/fetch-api|Fetch]]: API nativa de requisição que devolve Promise. [[wiki/entities/axios|Axios]] é a biblioteca equivalente, também com Promises.
5. [[wiki/concepts/async-await|async/await]] (ES2017): sintaxe que deixa a cadeia de Promises com cara de código síncrono.

## Por que importa no front-end

- A interface não trava enquanto a rede responde.
- Dá para atualizar só uma parte da página (base das [[wiki/concepts/single-page-application|SPAs]]).
- Tarefas que dependem umas das outras ficam em sequência (`await` encadeado); as independentes vão em paralelo de espera (`Promise.all`).

## No FrontPUSH, JavaScript aula 12

Em [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]], [[wiki/entities/nasser|Násser]] define síncrono como "ideia de ordem" e assíncrono como tarefas que "rodam no fundo da aplicação", com "ideia de processamento paralelo". Exemplo: requisição HTTP → JSON → objeto → cadastro. Lista AJAX, Axios, Promises, Fetch e async/await como as próximas aulas. A precisão: o que corre "no fundo" é o ambiente, e o código JS continua numa thread só.

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], a aula 14 mostra o assíncrono na aba Network: a requisição "demora um pouquinho [...] ela executa a página e em seguida faz a requisição". O `onreadystatechange` registrado depois do `send` ainda funciona porque a resposta só chega numa volta seguinte do event loop ([[wiki/concepts/xmlhttprequest]]).

Em [[wiki/sources/frontpush-promises-resolve-reject-then-catch]], o `Promise {<pending>}` no console demonstra o assíncrono: o log roda "imediatamente depois" da chamada, antes de a requisição voltar. O `then` roda quando a Promise assenta, como microtask.

## No JavaScript Ninja, semana 21, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-sync-vs-async]], "a maior parte dos comandos no JavaScript funciona de forma síncrona"; a assincronia vem com eventos, ação do usuário e temporizadores. A demo põe `document.addEventListener('click', ...)` entre `console.log('início')` e `console.log('fim')`: saem início e fim, e o callback só no clique. A aula atribui isso a uma "segunda thread" que guarda o listener; quem espera o clique é o navegador, e o callback volta à thread principal pelo event loop. Verificado no Node 22 com `setTimeout(..., 0)`: `inicio > fim > timeout 0`.

## No JavaScript Ninja, semana 21, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout]], o `setTimeout` é a primeira forma, além do listener, de "criar eventos assíncronos": entre `console.log('início')` e `console.log('fim')`, o callback de 1 s sai por último (verificado no Node 22: `inicio > fim > executou setTimeout`). Detalhes dos timers em [[wiki/concepts/settimeout-e-setinterval]].

## No JavaScript Ninja, semana 21, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]], 20 voltas de um `setTimeout` recursivo não travam a página ("eu consigo selecionar meu parágrafo"), "porque é um evento assíncrona". O callback do timer é uma task agendada, não um evento do DOM, mas o efeito é o mesmo: a thread fica livre entre as voltas.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], o "A" do Ajax: assíncrono é não deixar "uma operação que demanda muito consumo de recurso bloquear" e "manter a tela principal liberada para o usuário", como eventos e `setTimeout`. A aula fala em "tela secundária"; o JavaScript da página tem uma thread só, e quem espera a rede é o navegador ([[wiki/concepts/xmlhttprequest]]).

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]], o XHR com `false` no terceiro parâmetro do `open` é síncrono: a linha seguinte já tem a resposta, mas "a interface do usuário vai ficar travada", como o `for` gigante da semana 21; assíncrono lido na linha seguinte dá status 0. O Chrome marca o síncrono na thread principal como obsoleto.

## Key sources

- [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]]: FrontPUSH, JavaScript aula 12: síncrono × assíncrono e as ferramentas que vêm
- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: XHR assíncrono na aba Network
- [[wiki/sources/frontpush-promises-resolve-reject-then-catch]]: FrontPUSH, JavaScript aula 15: pending como prova do assíncrono
- [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]: FrontPUSH, React aula 02: JS assíncrono e requisições como pré-requisito
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: sync × async com console.log e listener de click
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: setTimeout como evento assíncrono criado à mão
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: timers não travam a página entre as voltas
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: for síncrono trava a página; console.time mede
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST com setRequestHeader
- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: teste assíncrono no Mocha com o callback `done`
