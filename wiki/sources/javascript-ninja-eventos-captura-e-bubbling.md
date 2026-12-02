---
type: source
title: "Eventos: useCapture e a função on (JavaScript Ninja, semana 25, vídeo 02)"
aliases: ["JavaScript Ninja eventos", "JS Ninja useCapture", "JS Ninja função on", "02 - Eventos"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, eventos, addeventlistener, usecapture, bubbling, captura, callback, abstracao, jquery, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-eventos-captura-e-bubbling.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Eventos: useCapture e a função on (JavaScript Ninja, semana 25, vídeo 02)

## TL;DR

Segundo vídeo da semana 25 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 15 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Explica enfim o `false` que o curso passa como terceiro argumento do `addEventListener` desde a semana 20 ([[wiki/concepts/propagacao-de-eventos-dom]]).

- **Marcação:** `div[data-js="div"] > a[data-js="link"] > span[data-js="span"]`, um script com IIFE e `'use strict'` ([[wiki/concepts/atributos-data-html]], [[wiki/concepts/iife]]).
- **Propagação:** com listeners no `a` e na `div`, clicar no `a` mostra "clicou no a" e depois o alert da `div`: "o evento propagou".
- **useCapture:** o terceiro parâmetro. `false` (padrão) vai do elemento clicado "pra cima" até o pai; `true` começa "a partir do pai até chegar no filho". Em navegadores antigos, omitir dava erro.
- **Na prática:** "quase sempre, cem por cento do tempo", `false`; `true` só se, "por algum motivo", o clique deve ser tratado fora do elemento antes dele.
- **A função `on(element, event, callback)`:** abstrai `document.querySelector(element).addEventListener(event, callback, false)`, como o `.on` do jQuery. O callback é passado sem executar, como na programação funcional ([[wiki/concepts/callback-javascript]], [[wiki/concepts/funcoes-de-primeira-classe]]).

## Key Claims

### Listener com preventDefault

- `document.querySelector('[data-js="link"]').addEventListener('click', function (event) { event.preventDefault(); alert('clicou no a') }, false)`. "Nada muito diferente do que já viu até agora."
- Clicar em qualquer parte do `a` (o `span` incluído) dispara o alert do `a`.

### O evento propaga

- Um listener de click na `div`, "tudo colado aqui" só para ver. "Quando eu clicar no a, ele vai dizer que clicou no a, e depois aqui. Por quê? Porque o a está dentro da div."

### O terceiro parâmetro

- "Esse falso aqui [...] vai dizer como vai ser a captura de eventos." Omitido, "ele assume como padrão o que é falso"; "em alguns navegadores, nas versões mais antigas, se você não passar, ele vai dar um erro dizendo que falta um parâmetro".
- "O nome desse parâmetro se chama useCapture. Se você procurar na MDN [...] pelo addEventListener."
- `true`: "vai começar a receber os eventos a partir do pai, até chegar no filho, ou até chegar no elemento que você clicou". `false`: "começa a aplicar primeiro no elemento que você clicou e vai propagando pra cima, até que ele chegue no elemento pai".
- Demonstração com `true`: clicar no `span` dispara `div`, depois `a`, depois `span`.
- "Dificilmente você vai usar isso daqui como true." "Você pode deixar como falso sem problemas."

### Abstraindo numa função

- `function on(element, event, callback) { document.querySelector(element).addEventListener(event, callback, false) }`. O nome é livre ("pode ser até addEvent").
- Chamadas: `on('[data-js="link"]', 'click', fn)`, o mesmo para `div` e `span`. "Basicamente, que é uma abstração para o nosso addEventListener [...] para não precisar ficar digitando isso aqui toda vez."
- Princípio: código que se repete vai para uma função com parâmetros ([[wiki/concepts/dry]]). A função literal passa "sem executar, para que, quando ocorreu o evento nesse elemento, essa função de callback, ela vai executar".
- "É uma função bem parecida com que a gente utiliza no jQuery para atrelar eventos." Bibliotecas fazem "uma abstração um pouco maior" para funcionar em outros browsers; o curso fica no JavaScript puro, ES5.

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para eventos do DOM. Precisões `[external]` pela MDN e pelo DOM Standard (WHATWG); demos no Chrome 156.

1. **Ordem verificada.** Listeners de click em `div`, `a` e `span`, clique no `span`: com `false`, `span > a > div`; com `true` em todos, `div > a > span`. Bate com a aula.
2. **São três fases, não dois "modos".** Todo evento faz captura (do `window` até o alvo), alvo e bubbling (de volta). O `useCapture` escolhe em qual fase o listener escuta; não muda o caminho do evento. Misturando `true` e `false` em elementos diferentes, todos os de captura rodam antes dos de bubbling ([[wiki/concepts/propagacao-de-eventos-dom]]).
3. **O "primeiro parâmetro é o elemento" está errado.** O elemento é o alvo do método; os parâmetros são o tipo, o listener (a função) e o terceiro. Hoje o terceiro pode ser um objeto: `{ capture, once, passive, signal }`. A obrigatoriedade antiga era do Firefox anterior à versão 6; verificado: `addEventListener('x', fn)` com dois argumentos funciona.
4. **Quando `true` serve:** escutar no pai eventos que não borbulham (`focus`, `blur`; ou usar `focusin`/`focusout`), e interceptar antes dos handlers dos filhos (análise, bloqueio de cliques durante um carregamento).
5. **`on` sem delegação.** A função faz `querySelector`, então pega só o primeiro elemento que casa e não atende elementos criados depois. O `.on` do jQuery aceita um seletor de delegação (`$(pai).on('click', 'li', fn)`), que é o ganho real da propagação ([[wiki/concepts/propagacao-de-eventos-dom]]).
6. **Legenda.** Trocas principais: "data já tá"/"data até"/"data mim"/"dado a"→data-js, "Didi"/"Dive"/"diga"/"dita"/"dívida"/"adivinhe"→div, "isso para"/"esporte"/"espelho"/"estúdio"/"display"→span, "no ar"→no a, "promete 20 mil isso"/"juventude"/"Luiz Eduardo"/"adiamento"/"dia 20"→addEventListener, "e uso que é"/"uso correto"→useCapture, "TRU"/"tu"→true, "Call Black"/"Calvet"/"qual beca"→callback, "ou site"→on, "de 4"/"dia quando"→jQuery, "S5 como scripting"→ES5, ECMAScript. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: onde a aula manda procurar o `useCapture`.

## Concepts

- [[wiki/concepts/propagacao-de-eventos-dom]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/funcoes-de-primeira-classe]]
- [[wiki/concepts/dry]]
- [[wiki/concepts/atributos-data-html]]
- [[wiki/concepts/iife]]

## Open Questions

- **"um script"** (legenda: "uma espécie", "meu clientes"), **"a IIFE e o use strict"** (legenda: "ai e existente"), **"data-js div"** (legenda: "data até que vive"), **"um span, com data-js span"** (legenda: "isso para com data já tá assim"), **"js/main"**, **"main.js"** (legenda: "Barra Mic", "impoluto JS"), **"atrelar um evento"** (legenda: "até lá"), **"event.preventDefault"** (legenda: "20 pontos de venda de fotos"), **"o document.querySelector"** (legenda: "a documentação do quadro Selecta", "ao Combate.com"), **"var div = document.querySelector, div"** (legenda: "vai dividir documento com Selecta Vivi"), **"O useCapture"** (legenda: "Curioso é que a abertura"), **"chamada on"**, **"addEvent"** (legenda: "até te vende"), **"o addEventListener, eu"** (legenda: "o lista Eduardo"), **"um alert"** (legenda: "um slide"), **"pro a [...] pro span"** (legenda: "por lá [...] por isso"), **"Se eu inverter"** (legenda: "Se da inventei"), **"clicar no span, primeiro no pai"** (legenda: "ficar nesse primeiro ano pai"), **"abstrair"** (legenda: "administrar"), **"extrair"** (legenda: "esse trailer"), **"pro listener"** (legenda: "Licínio"), **"jQuery"** (legenda: "de 4", "dia quando"), **"JavaScript"** (legenda: "jogo que"): média.
- **"algumas coisas que tinha vi, o primeiro dar até aqui, minha indicação"**, **"decidido a ronda até"**, **"um document... legal"**, **"da Net"**, **"Esse início de evento"**, **"No passado"**, **"Publicidade"**, **"com um comício"**, **"Leite, leite"**, **"como eleitor"**, **"dar um tapa"**, **"no Rio"**, **"o segundo parâmetro é porque só foi descoberto"** (é o listener), **"a lista de eventos atrelados"** (talvez listeners), **"um link gerado pelo lado da div"**, **"o bem feito dele"**, **"Esse alerta"**, **"como aquilo que utilizam"**, **"só time do elemento"**, **"A função do futsal"**, **"o veículo"**, **"o vice"**, **"o uso dele"**, **"a foto de captura"**, **"o Mickey"**, **"quando há igualdade [...] de qualidade"**, **"ele quer disputar normalmente"**, **"usar o computador"** (talvez o useCapture), **"Está fora isso"**: literais.

## Raw quotes

- "O nome desse parâmetro se chama useCapture."
- "Dificilmente você vai usar isso daqui como true."
- "É uma função bem parecida com que a gente utiliza no jQuery para atrelar eventos."
