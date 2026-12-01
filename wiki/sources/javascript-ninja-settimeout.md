---
type: source
title: "setTimeout e setInterval (JavaScript Ninja, semana 21, vídeo 02)"
aliases: ["JavaScript Ninja setTimeout", "JS Ninja setTimeout, setInterval e setTimeout recursivo", "02 - setTimeout"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, navegador, assincrono, settimeout, setinterval, timers, event-loop, callback, recursao, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-settimeout.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# setTimeout e setInterval (JavaScript Ninja, semana 21, vídeo 02)

## TL;DR

Segundo vídeo da semana 21 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 15,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Depois da teoria do [[wiki/sources/javascript-ninja-sync-vs-async|vídeo 01]], exemplos práticos de "jogar eventos ali na fila do JavaScript" com os temporizadores ([[wiki/concepts/settimeout-e-setinterval]]).

- **`setTimeout(callback, ms)`:** "um método de window", chamado sem o prefixo; o primeiro parâmetro é "uma função de [[wiki/concepts/callback-javascript|callback]]", o segundo, o tempo em milissegundos (1000 = 1 s).
- **A ordem:** `console.log('início')`, `setTimeout` de 1 s, `console.log('fim')` dão início, fim e, depois, "executou setTimeout". O callback foi "no ambiente", e um segundo depois o [[wiki/concepts/event-loop-performance-js|event loop]] o devolveu "para a thread principal" ([[wiki/concepts/javascript-assincrono]]).
- **`setInterval`** "funciona de forma parecida", mas "não para": joga o callback na fila a cada intervalo.
- **Cuidado com intervalos curtos:** a 100 ms, "não significa que após exatos 100 milissegundos ela vai executar"; significa que a função vai para a fila a cada 100 ms. "Mais de 600 vezes" na fila "pode deixar o teu código mais lento" (ver Precisões 2 e 3).
- **`setTimeout` recursivo:** uma função `timer` mostra um `counter` e chama `setTimeout(timer, 1000)` de novo; o `counter` fica fora da função "porque senão ele vai sempre iniciar zerado". Efeito "parecido" com o `setInterval` ([[wiki/concepts/recursao]]).
- **Duas premissas da recursão:** chamar a si mesma e "ter alguma forma de parar". Sem o timer, a recursão "na mesma thread" trava a aba por falta de memória (ver Precisões 4).
- **Parada:** um `if` de uma linha, sem chaves, quando o `counter` passa de 10 ([[wiki/concepts/estruturas-condicionais-javascript]]); a contagem para no dez.
- Próximo vídeo: "por que usar o setTimeout no lugar do setInterval" ([[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]).

## Key Claims

### setTimeout

- O `setTimeout` "vai nos ajudar a criar eventos assíncronos", "sendo utilizado como temporizador".
- A IIFE recebe `window` e `document` "para manter boas práticas que nós vimos na última aula" ([[wiki/concepts/iife]]).
- "Na verdade, ele é um método de window [...] posso chamar direto de setTimeout" ([[wiki/concepts/window-e-bom]]).
- "Ele recebe basicamente dois parâmetros: o primeiro é uma função de callback que vai ser executada, e o segundo parâmetro é um tempo em milissegundos."
- Se fosse síncrono, "ele iria mostrar o início, e esperar um segundo para mostrar essa frase, e depois [...] o fim". Na prática: "mostra o início, mostra o fim, e depois ele mostra 'executou setTimeout'".
- "O JavaScript pegou [...] essa função anônima que passou como o primeiro parâmetro [...] e colocou lá no ambiente [...] naquela segunda thread"; "um segundo depois [...] jogou de volta para a thread principal" (ver Precisões 1).

### setInterval

- "O setTimeout, ele executou apenas uma vez [...] após um segundo, e acabou." "A única diferença entre o setInterval e o setTimeout é que o setInterval não para: ele continua infinitamente rodando, e a cada tanto tempo ele fica jogando aquela função de callback."
- Com 100 ms, executa "muito mais rápido". "Não significa que após exatos 100 milissegundos ela vai executar [...] significa que a cada 100 milissegundos eu vou colocar um [callback] desse" na fila de eventos.
- "Eu já coloquei mais de 600 vezes a mesma função de callback para executar no meu event loop. Isso aqui, com o tempo, com certeza pode deixar o teu código mais lento." Como é "só um console.log", "não vai travar o meu browser".

### setTimeout recursivo

- Um contador começa em zero; a função mostra o `counter`, soma um e agenda a si mesma com `setTimeout`. A primeira tentativa chama a função errada; a versão final é uma função `timer` chamada uma vez, que agenda `setTimeout(timer, 1000)`.
- "O counter precisa ficar fora, porque senão ele vai sempre iniciar zerado" ([[wiki/concepts/escopo-javascript|escopo]]).
- Recursão: "você fazer com que um método ou uma função chame ela própria". O curso promete voltar ao tema.
- "Se eu não utilizar o setTimeout, ou seja, na mesma thread [...] vou chamar milhões de vezes a mesma função [...] a thread vai travar. Você não vai mais ter memória suficiente."
- "Uma função recursiva tem duas premissas": invocar a si própria e "ter alguma forma de parar".
- A parada usa o `if` "de uma única linha" da aula anterior, sem chaves: se o `counter` for maior que 10, não agenda de novo. Contagem: um a dez, e para.
- "Você pode utilizá-lo de forma recursiva para fazê-lo repetir [...] no lugar do setInterval", desde que tenha a condição de parada.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic cobre os timers do Node (`nodejs-core.md`: fase timers da libuv); o comportamento no navegador vem da MDN e da especificação HTML, marcado `[external]`. Testes no Node 22.

1. **"Segunda thread"** de novo: quem conta o tempo é o ambiente (o navegador), e o callback volta pela fila de tasks para o event loop da mesma thread principal (o ajuste já feito em [[wiki/sources/javascript-ninja-sync-vs-async]]). Verificado no Node 22: `inicio > fim > executou setTimeout`.
2. **O atraso é mínimo, não exato.** A aula diz isso para o `setInterval`, e vale para o `setTimeout` também. Verificado: `setTimeout(fn, 100)` com a thread presa por 300 ms dispara em ~303 ms. `[external]` No navegador, timeouts aninhados a partir do quinto nível têm piso de 4 ms, e abas em segundo plano, cerca de 1 s ([MDN, setTimeout](https://developer.mozilla.org/en-US/docs/Web/API/Window/setTimeout)).
3. **`setInterval` não acumula na fila.** As "mais de 600 vezes" a 100 ms são um minuto de execuções, uma de cada vez, não 600 callbacks esperando. Verificado: intervalo de 100 ms com callback de 250 ms roda 6 vezes em ~1,3 s (não 13). `[external]` A especificação só agenda a próxima volta depois que o callback roda ([HTML Standard, timers](https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html#timers)). O custo real de um intervalo curto é ocupar a thread com frequência; um callback pesado trava a página como um loop síncrono.
4. **Recursão direta não "trava por memória" aos poucos: estoura a pilha.** Verificado: `function f(){f()}` lança `RangeError: Maximum call stack size exceeded` em milissegundos ([[wiki/concepts/recursao]]). O `setTimeout` recursivo não tem esse problema: cada volta começa numa task nova, com a pilha vazia (verificado: a profundidade da pilha na décima chamada é a mesma). Por isso nem é recursão no sentido da pilha; é reagendamento.
5. **Parar sem `if`.** A aula não mostra `clearTimeout`/`clearInterval`. Os dois timers devolvem um id; `clearInterval(id)` é o jeito de parar um `setInterval`, que não tem condição de parada própria ([[wiki/concepts/settimeout-e-setinterval]]).
6. **setInterval × setTimeout recursivo** (a pergunta deixada para o vídeo 03): o recursivo garante a pausa entre o fim de uma execução e o início da próxima e pode mudar o atraso a cada volta; o `setInterval` mira uma frequência fixa a partir do início de cada volta.
7. **"Um método de window".** `[external]` No navegador sim (`window.setTimeout === setTimeout`); no Node, `setTimeout` é global e devolve um objeto `Timeout`, não um número.
8. **Legenda.** Trocas principais: "set Maldos"/"site TMZ"/"sete terremotos"/"sete altos"/"se tem Malt"/"set Maude"/"site Time Out"/"site termal"/"site they Malt"/"sistema"→setTimeout, "set internauta"/"7 intervalo"/"sétimo dia"/"o site" (no contexto do intervalo)→setInterval, "Calvet"/"cabeca"/"backup"/"qualquer é"→callback, "golpe"/"20 loop"→event loop, "cautela"/"canteiro"/"Calder"/"Caltech"/"carro"/"cauda"→counter, "Taiguara"/"Thayer"/"Taiba"/"time"→timer, "corrupção"/"comissionada"/"reconhecida"→recursão/recursiva, "hífen"/"Wi"/"Wi-Fi"/"livro"→if, "os achados"→as chaves, "Todd"/"Fed"/"tese"→thread, "há cinco anos"/"há anos"→assíncronos. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/settimeout-e-setinterval]]
- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/event-loop-performance-js]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/recursao]]
- [[wiki/concepts/estruturas-condicionais-javascript]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/iife]]

## Open Questions

- **"o event loop"** (legenda: "o golpe"), **"o setInterval"** (legenda: "o site", em seis lugares, pelo contexto), **"o setTimeout"** (legenda: "o sistema", "site temático", "site mouse", "site vai mal"), **"counter"** (legenda: "cautela", "canteiro", "Calder", "Caltech", "carro", "cauda", "quanto"), **"timer"** (legenda: "Taiguara", "Thayer", "Taiba", "time"): o nome das variáveis é reconstrução pelo som. Média.
- **"a cada 100 milissegundos"** (legenda: "a cabeça em milissegundos"), **"for maior 10"** (legenda: "formar 10"), **"Quando o if tem"** (legenda: "Quando enfim tem"), **"as chaves"** (legenda: "os achados"), **"um método desse"** (legenda: "um metro desse"), **"assíncrona do JavaScript"** (legenda: "Há cinco anos o JavaScript"), **"métodos assíncronos"** (legenda: "métodos assim inclusive"): média.
- **"no dia 21"**, **"foi 21"**, **"no meu e 29"**, **"no mundo dia 29"** (provavelmente "event loop", como "20 loop"), **"naquele ano"** (talvez "naquele loop"), **"no meu estado"** (talvez "event loop"), **"do site do evento"** (talvez "loop de evento"): literais.
- **"esse negócio do Lucas"** (talvez "do loop"), **"essa parte da aventura"** (talvez "do event loop"), **"o Word tiles"** e **"fora com o cálice vivendo fora de tempo"** (talvez o `addEventListener` e o `setTimeout`), **"o Buzz"**, **"O rio DOC [...] no blog"** (talvez os parâmetros `win, doc` da IIFE), **"os consoles logo que vão passar o window"**, **"pendurar ele assim, maluco, como o método de treino"** (talvez `window.setTimeout`), **"tinha um método assíncrona"**, **"percebe que tem Maud"** (talvez "pro setTimeout"), **"o site tem maldito sentido eu vão"** (talvez "o setTimeout e o setInterval, eles vão"), **"a estrela que está incrementando"** (o contador de mensagens repetidas do console?), **"uma folha Excel"** (talvez "uma função"), **"somar ao contratado"**, **"eu não me dava esse plano de minha função é"**, **"essa função está mim"** / **"está em mente"** (talvez o nome da função), **"chamar se sim"**, **"o que tema"**, **"o local ter mais counter"** (talvez `counter++`), **"seis meses"**, **"Só tenho imóveis"**, **"a função da M"**, **"a relação"**, **"a metade vai ficar bloqueada"**, **"aquela bonitona dedicada"**, **"Se eu chamar assim você está mal"**, **"meter a mão"**, **"o seu conteúdo"** (talvez o counter), **"dar um jeito"** (talvez um `return`), **"você está em mal de altíssima"**, **"coisa propuseram"**, **"nesse britânico"**, **"setTimeout animal"**: literais.

## Raw quotes

- "o setInterval não para: ele continua infinitamente rodando"
- "não significa que após exatos 100 milissegundos ela vai executar"
- "a segunda premissa de uma função recursiva é ter alguma forma de parar"
