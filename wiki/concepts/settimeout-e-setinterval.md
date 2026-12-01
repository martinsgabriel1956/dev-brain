---
type: concept
title: "setTimeout e setInterval"
aliases: ["setTimeout", "setInterval", "clearTimeout", "clearInterval", "timers do JavaScript", "temporizadores JavaScript", "setTimeout recursivo"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [javascript, assincrono, timers, settimeout, setinterval, event-loop, callback, navegador, nodejs, lang-dynamic]
skill: lang-dynamic
status: stub
---

# setTimeout e setInterval

Os temporizadores do ambiente (navegador ou Node), não da linguagem. `setTimeout(fn, ms)` agenda `fn` para rodar **uma vez**, depois de pelo menos `ms` milissegundos; `setInterval(fn, ms)` agenda **repetidamente**, a cada `ms`. Os dois devolvem um id, que `clearTimeout(id)` e `clearInterval(id)` cancelam. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Window/setTimeout, https://developer.mozilla.org/en-US/docs/Web/API/Window/setInterval

```js
var id = setTimeout(function () { console.log('depois'); }, 1000);
console.log('antes');         // antes > depois
clearTimeout(id);             // cancela, se ainda não disparou
```

## Como se encaixam no event loop

- O ambiente conta o tempo; quando vence, o [[wiki/concepts/callback-javascript|callback]] vira uma task na fila, e o [[wiki/concepts/event-loop-performance-js|event loop]] o roda quando a pilha esvazia ([[wiki/concepts/javascript-assincrono]]).
- **O atraso é mínimo, não exato.** Verificado no Node 22: um `setTimeout(fn, 100)` com a thread ocupada por 300 ms dispara em ~303 ms. `setTimeout(fn, 0)` também espera o código síncrono terminar.
- `[external]` No navegador, timeouts aninhados a partir do quinto nível sobem para no mínimo 4 ms, e abas em segundo plano são limitadas a cerca de 1 s.
- `[skill: lang-dynamic]` No Node, os timers são a primeira fase do loop da libuv (`nodejs-core.md`); Promises (microtasks) rodam antes de qualquer timer.

## setInterval × setTimeout recursivo

- **`setInterval` não empilha chamadas atrasadas.** Verificado no Node 22: intervalo de 100 ms com callback que leva 250 ms roda 6 vezes em ~1,3 s, não 13. `[external]` O HTML define o mesmo: a próxima volta só é agendada depois que o callback roda (https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html#timers).
- **`setTimeout` recursivo** (o callback agenda o próximo `setTimeout`) garante a pausa **entre o fim de uma execução e o início da próxima**, pode mudar o atraso a cada volta e para quando a função não agenda mais.
- **Não cresce a pilha.** Cada volta começa numa task nova: verificado no Node 22, a profundidade da pilha fica igual na décima chamada. A recursão direta (sem timer) estoura em `RangeError: Maximum call stack size exceeded` ([[wiki/concepts/recursao]]).

## Armadilhas

- Passar `fn()` em vez de `fn` executa na hora e agenda o retorno.
- `this` dentro de um callback comum não é o objeto de origem (arrow function ou `bind`).
- Esquecer o `clearInterval` (ou o cleanup no React) vaza callbacks; ver [[wiki/concepts/stale-closure]].
- Callback pesado num intervalo curto ocupa a thread principal e trava a página do mesmo jeito que um loop síncrono.

## No JavaScript Ninja, semana 21, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout]], `setTimeout` é "um método de window" que recebe "uma função de callback" e "um tempo em milissegundos"; entre `console.log('início')` e `console.log('fim')`, a saída é início, fim e, um segundo depois, "executou setTimeout". `setInterval` "não para". A aula diz que, a 100 ms, o intervalo põe a função "mais de 600 vezes" na fila e pode deixar a aplicação lenta (as 600 são execuções ao longo de um minuto, não chamadas acumuladas). O fecho é o `setTimeout` recursivo com um contador e um `if` de parada; o próximo vídeo promete explicar por que preferi-lo ao `setInterval`.

## No JavaScript Ninja, semana 21, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]], a resposta à pergunta do vídeo 02: o `setTimeout` recursivo "só coloca na fila o próximo setTimeout quando aquele primeiro já foi executado", e a recomendação é usá-lo sempre, deixando o `setInterval` para intervalos longos. A aula chama a diferença de "performance"; é de ritmo. Verificado no Chromium do app, atraso de 50 ms e callback de 30 ms: o recursivo começa em 0, 80, 160 e 241 ms; o `setInterval`, em 51, 100, 150 e 200 ms. A aula também mostra o cancelamento: o id fica em `var temporizador`, e o click de um botão chama `clearTimeout(temporizador)` (ou `clearInterval`). Os ids saíram 1, 2 e 3 em chamadas seguidas, de uma lista compartilhada: `clearTimeout` parou um `setInterval`.

## Key sources

- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: setTimeout, setInterval e setTimeout recursivo com condição de parada
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: recursivo × setInterval (ritmo); clearTimeout/clearInterval pelo id
