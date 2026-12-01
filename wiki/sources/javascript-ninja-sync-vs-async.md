---
type: source
title: "Sync vs async: a natureza assíncrona do JavaScript (JavaScript Ninja, semana 21, vídeo 01)"
aliases: ["JavaScript Ninja sync vs async", "JS Ninja síncrono e assíncrono", "01 - Sync vs async"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, navegador, sincrono, assincrono, thread, single-thread, bloqueio, event-loop, callback, addeventlistener, eventos, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-sync-vs-async.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Sync vs async: a natureza assíncrona do JavaScript (JavaScript Ninja, semana 21, vídeo 01)

## TL;DR

Primeiro vídeo da semana 21 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], gravado depois da revisão do desafio 20. Antes de continuar com eventos, a aula explica por que o JavaScript é assíncrono ([[wiki/concepts/javascript-assincrono]]).

- **Síncrono:** um comando depois do outro. Três `console.log` saem na ordem 1, 2, 3; um `for` no meio imprime tudo antes do próximo log. "A maior parte dos comandos no JavaScript" é síncrona.
- **Assíncrono:** eventos, esperar ação do usuário, temporizadores.
- **Uma única [[wiki/concepts/thread|thread]]:** o JavaScript roda numa thread; um comando demorado bloqueia tudo.
- **Demo do bloqueio:** um `for` com 10 mil `console.log` trava a página; não dá para selecionar um parágrafo até o loop terminar ([[wiki/concepts/event-loop-performance-js]]).
- **O event loop:** desenhado como um círculo "numa thread separada", ao lado do retângulo da thread principal. O listener vai "numa fila" e fica "girando nessa segunda thread"; a thread principal fica livre (ver Precisões 1).
- **Demo com `document.addEventListener('click', ...)`** entre `console.log('início')` e `console.log('fim')`: saem início e fim; "clicou no documento" só aparece no clique, uma vez por clique ([[wiki/concepts/event-listener-javascript]]).
- **[[wiki/concepts/callback-javascript|Callback]]:** "uma função de retorno", lançada na thread principal quando o evento acontece, "não exatamente na hora em que ela estava declarada".
- Próximo vídeo: "outras formas também de criar eventos assíncronos" (a pasta segue com `setTimeout` e `setTimeout` × `setInterval`; o primeiro é [[wiki/sources/javascript-ninja-settimeout]]).

## Key Claims

### Síncrono

- "Sincronismo, na verdade, significa quando você tem um evento, ou um comando [...] que acontece um comando após o outro."
- Com `console.log` 1, 2 e 3: "a ordem que vai ser mostrado pra mim no console vai ser exatamente essa", "porque o console.log, eu sei que é síncrono".
- "A maior parte dos comandos no JavaScript funciona de forma síncrona." A assincronia aparece "quando nós precisamos trabalhar com eventos [...] aguardar uma ação do usuário, ou [...] fazer um temporizador".
- Um `console.log` antes de um `for` e outro dentro: sai o zero, depois o loop, sem pular nada. Com `i < 10` o 10 não aparece; com `<=`, aparece ([[wiki/concepts/estruturas-de-repeticao-javascript|for]]).

### Uma thread

- "O JavaScript, ele trabalha somente com uma thread." Num processador de quatro cores, num deles "o processador está executando o JavaScript" (ver Precisões 5).
- "Ele precisará executar os comandos um após o outro. E se tiver um comando que bloqueie", tudo fica "completamente bloqueado".

### O bloqueio

- Mil iterações "demora um pouco mais"; 10 mil "demorou um bom tempo", o console vai "mostrando aos poucos", e "isso aqui está travando toda a minha navegação" (ver Precisões 3).
- "Imagina você trabalhando com uma aplicação grande [...] O que acontece [...]? Você vai bloquear todo o acesso do usuário." Um campo para preencher fica inacessível.
- Demo com um parágrafo: "eu não consigo selecionar o texto [...] enquanto não termino aquelas iterações". "Porque o for é o método síncrono do JavaScript. Ele bloqueia a ação [...] ele não libera [a] thread" (ver Precisões 4).

### O event loop

- O event loop "funcionava mais genericamente como um círculo, já que ele fica rodando numa thread separada", ao lado da "thread principal", que executa "os teus arquivos [...] o teu site, o formulário".
- Um processo síncrono demorado na thread principal "vai automaticamente bloquear totalmente".
- "Para que serve, então, o event loop do JavaScript?" Ao criar um listener para um elemento do [[wiki/concepts/dom|DOM]], "ele pega o listener, ele coloca numa fila"; "eles ficam girando nessa segunda thread, e o teu thread principal fica liberada". Sem isso, "a thread fica bloqueada [...] até que o usuário [...] fizesse alguma ação" (ver Precisões 1).

### Eventos e callbacks

- `console.log('início')`, um listener de click no `document` com callback `console.log('clicou no documento')`, `console.log('fim')`. Ao carregar: início e fim; o terceiro log só no clique, e "quantas vezes eu clicar".
- "Aquele evento foi jogado aqui numa fila [...] ficou ouvindo esse evento". No clique, "o event loop joga pra minha thread principal aquela função de callback, executa ela".
- "Callback, que significa um retorno. Uma função de retorno." A função "vai ser lançado para minha thread principal e vai ser executado, não exatamente na hora em que ela estava declarada" (ver Precisões 6).

### Encerramento

- "A gente vai aprender algumas formas melhores de trabalhar com o assincronismo [...] como a gente faz para tratar essa informação aos poucos" sem bloquear a thread principal.
- "Não é só com o listener no evento. A gente tem outras formas também de criar eventos assíncronos [...] no próximo vídeo."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic cobre o event loop do Node (`nodejs-core.md`: fases da libuv, microtasks); o do navegador vem da MDN e da especificação HTML, marcado `[external]`. Teste rápido no Node 22.

1. **Não há "segunda thread" girando o listener.** `[external]` O listener fica guardado no próprio elemento (o `document`), não numa fila. Quando o clique acontece, o navegador põe uma **task** na fila; o event loop roda na **mesma** thread principal e executa o callback quando a pilha esvazia ([HTML Standard, event loops](https://html.spec.whatwg.org/multipage/webappapis.html#event-loops), [MDN, Execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model)). Quem espera o clique é o navegador (o "ambiente"), não uma thread de JavaScript. A wiki já registrou o mesmo ajuste para o FrontPUSH ("é o ambiente, não outra thread JS", [[wiki/concepts/event-loop-performance-js]]) e o modelo pilha + fila + loop do JStack. A segunda metade da aula ("o event loop joga pra minha thread principal") é a parte certa.
2. **A ordem início → fim → callback** vale para qualquer callback assíncrono. Verificado no Node 22 com `setTimeout(..., 0)` no lugar do clique: `inicio > fim > timeout 0`. O callback espera a pilha esvaziar, mesmo com atraso zero ([[wiki/concepts/javascript-assincrono]]).
3. **Os 10 mil itens são lentos por causa do console.** Verificado no Node 22: o `for` de 0 a 10000 só somando leva ~0,35 ms; com `console.log` em cada volta, ~48 ms (saída para `/dev/null`). No DevTools, cada linha também é desenhada, e aí vêm os segundos da aula. A lição continua certa: enquanto o loop roda, a thread principal não trata clique, seleção nem pintura. Trabalho pesado de verdade vai para um Web Worker ou é dividido em pedaços ([[wiki/concepts/event-loop-performance-js]]).
4. **`for` não é "método".** É uma instrução; qualquer código síncrono longo bloqueia do mesmo jeito (a wiki já tem o `while (true)` da semana 6). Ver [[wiki/concepts/estruturas-de-repeticao-javascript]].
5. **"Num desses cores"** é imagem didática. `[external]` O sistema operacional move a thread entre núcleos; o navegador usa vários processos e threads (rede, compositor, GPU), e a **página** tem uma thread principal para o JavaScript, o layout e a pintura ([[wiki/concepts/thread]]). Paralelismo de JavaScript existe com Web Workers, cada um com seu event loop.
6. **"Callback significa retorno."** `call back` é "chamar de volta": quem recebe a função a chama depois. Callback não é sinônimo de assíncrono: o de `forEach`, `map` e `replace` roda na hora ([[wiki/concepts/callback-javascript]], semanas 13, 14 e 17).
7. **Microtasks não aparecem.** `[skill: lang-dynamic]` Além da fila de tasks (eventos, timers), há a de microtasks (Promises), esvaziada antes da próxima task. O curso ainda não chegou a Promises ([[wiki/concepts/javascript-assincrono]]).
8. **Legenda.** Trocas principais: "5 e 5"→sync e async, "dia 5"→de async, "natureza 5"→natureza async, "há cinco anos"→assíncrono (no fim), "Maciel"→Daciuk, "índia"→Ninja, "Fotolog"/"apontou logo"/"compulsório ponto logo"→console.log, "Toad"/"Ted"/"Fruet"/"Atwood"/"tese"/"tela"→thread, "atividade"/"estratégia"→thread (principal), "cortes"→cores, "fora"/"forte"/"foco"→for, "interação"→iteração, "Edu Lobo"/"ele intitulou"→event loop, "Calvet"/"backup"/"Malbec"/"qual beque"/"Cauby"→callback, "lista"/"Liceu"/"Alice"→listener, "fonte chão"→function, "filha com o iOS 7"→IIFE com o use strict. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/event-loop-performance-js]]
- [[wiki/concepts/thread]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/estruturas-de-repeticao-javascript]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/iife]]

## Open Questions

- **"sync e async"** (legenda: "5 e 5") vem do título do arquivo; **"de async"** ("dia 5") e **"natureza async"** ("natureza 5"): média.
- **"funciona de forma síncrona"** e **"a assincronia"** (legenda: "assíncrona", "a sincronia"), **"o assincronismo"** ("o sincronismo"), **"eventos assíncronos com"** ("eventos assim como"): a legenda engole ou cria o "a" inicial; a escolha segue o sentido. Média.
- **"IIFE com o use strict"** (legenda: "filha com o iOS 7"), **"index.html"** ("ideia que HTML"), **"um script"** ("uma escrita"), **"mostrando"** ("almoçando"), **"o 11"** ("onde"), **"o for é"** ("o foco é"), **"as iterações"** ("as alterações"), **"o event loop do"** ("ele intitulou pelo"), **"processo síncrono"** ("processo incluído"), **"thread principal"** ("atividade"/"estratégia"), **"console.log 'clicou'"** ("apontou alguém que ficou"): média.
- **"todos os teus métodos há cinco anos"**: provavelmente "síncronos" pelo sentido, mas o som puxa "assíncronos"; literal.
- **"algo chamado tido como"** (talvez "event loop"), **"e 21 e 28 ele ficou ouvindo"** (talvez "e o event loop"), **"que esse evento ele falhar por 20 anos"** (talvez "é assíncrono"), **"que eu já vi escrito faz"** e **"como o que eu já vi"** (talvez "o JavaScript faz"), **"fica no ambiente"** (talvez "no event loop"), **"document. eletrônico terminando com meu ponto de vista"** (o `addEventListener`), **"que ele começou logo"** (talvez "o console.log"): literais.
- **"entre eles Taiti"**, **"o meu dia de escrever [...] estava na minha vida"**, **"um igual a zero, fazer igual [...] bem mais mais"** (o `for` com `i = 0` e `i++`), **"os números do modesto"**, **"a música no final"**, **"mil horas de subida"**, **"Resultado assim, 150"**, **"texto do meu melhor"**, **"ele não volta em mais uma thread"**, **"nessa até aquela"**, **"a tutela"**, **"vetar tal"**, **"uma função de com"**: literais.

## Raw quotes

- "o JavaScript, ele trabalha somente com uma thread"
- "o event loop joga pra minha thread principal aquela função de callback"
- "não exatamente na hora em que ela estava declarada"
