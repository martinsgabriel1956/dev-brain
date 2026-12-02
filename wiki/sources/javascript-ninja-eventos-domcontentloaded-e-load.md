---
type: source
title: "Eventos: posição dos scripts, DOMContentLoaded e load (JavaScript Ninja, semana 27, vídeo 01)"
aliases: ["JS Ninja DOMContentLoaded", "JS Ninja window load", "01 - Eventos (semana 27)"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, eventos, domcontentloaded, load, carregamento-de-scripts, script-no-head, addeventlistener, iife, http-1-1, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-eventos-domcontentloaded-e-load.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Eventos: posição dos scripts, DOMContentLoaded e load (JavaScript Ninja, semana 27, vídeo 01)

## TL;DR

Primeiro vídeo da semana 27 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. "A posição dos scripts no HTML importa", e dois eventos resolvem o problema de rodar código antes da hora ([[wiki/concepts/domcontentloaded-e-load]], [[wiki/concepts/carregamento-de-scripts]]).

- **Script no `head`** que mexe no `document.body` quebra: "não pode ler a propriedade appendChild de null". O browser lê "de cima para baixo" e, ao achar um `<script>`, "para todo o carregamento", baixa e executa; o `body` ainda não existe.
- **`DOMContentLoaded`** (evento do `document`): dispara quando o documento foi lido, sem esperar imagens. Com `doc.addEventListener('DOMContentLoaded', afterDOMContentLoaded, false)`, o script volta a funcionar no `head`.
- **`doc` no [[wiki/concepts/iife|IIFE]]:** quem usa muito o `document` pode recebê-lo como parâmetro e usá-lo "de forma local".
- **Script no fim do `body`** continua a boa prática do curso: roda depois que o DOM existe, e um script pesado no topo atrasa a página.
- **`load` do `window`:** espera tudo, imagens inclusive (demo com uma imagem grande: o alert do `DOMContentLoaded` vem antes da imagem, o do `load` depois). Carregamento assíncrono fica de fora e será visto depois.

## Key Claims

### O erro do script no topo

- "A primeira coisa que eu quero dizer [é] que a posição dos scripts no HTML importa."
- O script que monta o fragmento, movido para o `head`: "Ele vai dizer que não pode ler a propriedade appendChild de null [...] O document.body não existe [...] nesse momento aqui o body ainda não foi carregado."
- "Carregamento acontece sempre de cima para baixo [...] quando encontra a tag de script, o que que ele faz? Ele para todo o carregamento da tela, aí ele baixa aquele script [...] e o que tiver que ser executado, ele executa."
- "Depois que ele foi carregado, aí o nosso script já executou. Aí não adianta mais."

### DOMContentLoaded

- "Um evento chamado DOMContentLoaded, que é um evento de document, que o document dispara [...] exatamente no momento em que todo o nosso documento foi carregado. Isso independe de conteúdo interno no HTML, independe de imagem."
- Uso: "quando a gente precisa manipular elementos HTML e a gente não espera que eles estejam prontos mesmo [...] eu só preciso que esses elementos existam na tela."
- Código: o corpo do script vai para `function afterDOMContentLoaded() { ... }` e entra `doc.addEventListener('DOMContentLoaded', afterDOMContentLoaded, false)`. "Da mesma forma [que] um elemento normal, só que [...] ele só dispara a partir do document."
- "Quem está usando várias vezes o document pode adicionar aqui no nosso IIFE, que passa aqui como doc, para que a gente utilize ele de forma local, ao invés de utilizar ele de forma global."

### Por que o script no fim do body

- Dois motivos para o curso usar o fim do `body` até agora: não usava `DOMContentLoaded`, e "no HTTP 1, que é o HTTP 1.1 [...] quando existe uma tag de script [...] até que todo o conteúdo daquele script seja baixado [...] e seja executado".
- "Se o teu script for muito grande, o teu site vai demorar uma cara para carregar."
- "Como boa prática, manter o teu script lá no final do body, antes do fechamento do body, porque a partir daí ele vai sempre executar depois que o DOM tiver carregado."

### DOMContentLoaded não espera imagens; load espera

- Com um `alert('DOMContentLoaded')` e uma imagem grande no topo: "ele deu a mensagem DOMContentLoaded. Não aparece nenhuma imagem ainda. Quando eu der ok, aí ele vai começar a carregar imagem."
- "Depois que o DOM estiver pronto, independente se tiver milhões de imagens, ele não vai esperar as imagens carregarem."
- "Aí você tem um evento em window chamado load [...] ele vai esperar no primeiro carregamento de qualquer coisa, desde que esse carregamento não seja assíncrona."
- `window.addEventListener('load', afterWindowLoad, false)`: "ele carregou a imagem, e depois que ele disparou o window load." Um erro de maiúscula no nome da função atrasa a demo.
- "A não ser que você [...] esteja carregando alguma coisa assincronamente; aí não tem como saber se aquilo já foi carregado ou não."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para eventos do DOM ou carregamento de página. Precisões `[external]` pelo HTML Standard (WHATWG, seção "The end", https://html.spec.whatwg.org/multipage/parsing.html#the-end) e pela MDN (https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event, https://developer.mozilla.org/en-US/docs/Web/API/Window/load_event), sem fetch nem demo no navegador.

1. **Quem bloqueia é o parser de HTML, não o HTTP/1.1.** A aula atribui a pausa no `<script>` ao HTTP 1.1. `[external]` A pausa é regra do HTML: script clássico sem `defer`/`async` é *parser-blocking* em qualquer versão de HTTP, porque ele pode mudar o documento enquanto é lido ([[wiki/concepts/script-async-defer]]). O HTTP/2 muda quantas requisições correm em paralelo, não essa regra.
2. **A mensagem de hoje.** `[external]` O Chrome atual escreve "Cannot read properties of null (reading 'appendChild')"; é um `TypeError` porque `document.body` é `null` enquanto o parser está no `head`.
3. **`DOMContentLoaded` também espera os scripts `defer`.** `[external]` Ele dispara depois que o HTML foi lido **e** os scripts `defer` (e módulos) rodaram; não espera imagens, iframes nem scripts `async`. Folhas de estilo não o atrasam por si, mas um script síncrono depois de um CSS espera o CSS, e aí o evento também. Hoje, `<script defer>` no `head` resolve o mesmo problema sem listener ([[wiki/concepts/carregamento-de-scripts]]).
4. **"Desde que não seja assíncrono" vale só em parte.** `[external]` O `load` do `window` espera imagens, CSS, iframes e também scripts `async` presentes no HTML. O que ele não espera é o que o código busca depois (`fetch`, XHR, imagens criadas após o evento).
5. **Registrar tarde perde o evento.** `[external]` Se o código adiciona o listener depois que o `DOMContentLoaded` já disparou (script carregado dinamicamente, por exemplo), a função nunca roda. A checagem é `document.readyState`: `'loading'` → escute o evento; senão, chame direto.
6. **O `false` no fim** é o `useCapture`, já visto na semana 25 ([[wiki/concepts/propagacao-de-eventos-dom]]); nesses eventos não muda nada, a aula o passa "pra manter o padrão".
7. **`doc` no IIFE** repete o padrão do curso de passar globais como parâmetro ([[wiki/concepts/iife]]): o nome local encurta e pode ser minificado.
8. **Legenda.** Trocas principais: "Dom Content Loud"/"contém loura"/"Content Laurent"/"dão conta a loura"/"um contexto Cloud"/"eu dou um contentor Lord"/"Não contente Loreto"→DOMContentLoaded; "hepta conta loura"→afterDOMContentLoaded; "Windows"/"Windows XP"→window; "Cloud"/"Loud"/"UOL"/"Lloyd"→load; "aprende tio"/"apelidado"/"apêndice"→appendChild; "Dino"/"nu"→null; "Bari"/"baile"/"blog"→body; "Read"/"Red"/"Reddit"/"rede"/"rádio"→head; "dono"/"os time"→DOM; "Brasil"→browser; "tapinha"→TypeError; "série C"→src; "dia"→IIFE; "Doc disse que nem"→doc.addEventListener. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/domcontentloaded-e-load]]
- [[wiki/concepts/carregamento-de-scripts]]
- [[wiki/concepts/script-async-defer]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/propagacao-de-eventos-dom]]
- [[wiki/concepts/critical-rendering-path]]

## Open Questions

- **O código do início:** "aquele nosso código do documento que acabou de criar, que adiciona matéria de texto p [...] 4 ou C" e, no fim, "criou o nosso fragmento". Parece o `DocumentFragment` da correção do desafio 26, que não foi transcrita. "matéria" e "4 ou C" ficaram literais.
- **"o script no topo"** (legenda: "o que fica"), **"já, já eu vou mostrar"** (legenda: "até hoje"), **"logo a tag HTML"** (legenda: "logo até HTML"), **"quando encontra a tag de script, o que que ele faz"** (legenda: "um quanto Mantega disse que verifiquei que ele faz"), **"uma função chamada... ContentLoaded, afterDOMContentLoaded"** (legenda: "uma versão da chamada Content Cloud da AT&T dão conta de cloud"), **"um event listener no document"** (legenda: "um link no dia 20 no documento"), **"no elemento comum"** (legenda: "como"), **"até agora no body"** (legenda: "até Yola no baile"), **"que [se] você deixou o script no head"** (legenda: "que você deixou escrito no rádio"), **"o teu script"** (legenda: "o triciclo"/"o texto que repeti"), **"ela não terminou de baixar"** (legenda: "tem medo"), **"milhões de imagens"** (legenda: "milhões de mais"), **"Ah, mas e se"** (legenda: "a mala e"), **"window.addEventListener, evento load"** (legenda: "Windows Phone Evangelista eventualmente"), **"afterWindowLoad"** (legenda: "terminou Lloyd"), **"o false aqui"** (legenda: "a fase que"), **"de forma assíncrona"** (legenda: "síncrona"; o contexto, "de forma que não bloqueie", pede assíncrona): média.
- **"a gente tirou o nosso script [...] clique aqui no final"**, **"sem aquele script"**, **"se apreciado"**, **"estava de uma, uma década"**, **"Independente se tenho mais um grande"**, **"Estou deixá aqui"**, **"Vou te chamar uma realidade"**, **"Pensei em ser essa imagem"**, **"para discussão estado"**, **"contei aqui"**, **"ela me deixou abrir o body em abril"**, **"vai encarregar página"**, **"esse meu leite aqui"**, **"o afterWindow, o comando"**: literais.

## Raw quotes

- "A posição dos scripts no HTML importa."
- "Eu só preciso que esses elementos existam na tela. Não interessa se já terminou de carregar ou não."
- "Depois que o DOM estiver pronto, independente se tiver milhões de imagens, ele não vai esperar as imagens carregarem."
