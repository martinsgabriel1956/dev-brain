---
type: concept
title: "window e BOM (Browser Object Model)"
aliases: ["window", "BOM", "Browser Object Model", "objeto global do navegador", "location", "globalThis"]
date_created: 2026-11-16
date_updated: 2026-12-03
source_count: 11
tags: [javascript, navegador, window, bom, location, dom, web-apis]
skill: lang-dynamic
status: stub
---

# window e BOM (Browser Object Model)

No navegador, `window` é o objeto global: as variáveis globais e as APIs do ambiente ficam nele. "BOM" é o nome informal do conjunto de objetos do navegador fora do documento. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Window

## O que fica em window

- `window.document`: o [[wiki/concepts/dom]], a árvore do documento.
- `window.location`: a URL atual (`href`, `pathname`, `search`, `hash`) e navegação (`assign`, `reload`).
- `window.history`, `window.navigator`, `window.screen`.
- `localStorage`, `sessionStorage`, `fetch`, `setTimeout`, `console`.
- Eventos da janela: `resize`, `scroll`, `load`.

`window.document.querySelector` e `document.querySelector` são a mesma coisa, porque o global dispensa o prefixo.

## DOM × BOM × linguagem

| Camada | Exemplos | Onde existe |
|---|---|---|
| Linguagem ([[wiki/concepts/ecmascript]]) | `Array`, `String`, `Math`, `JSON` | navegador e Node |
| DOM | `document`, `Element`, `querySelector`, `classList` | navegador |
| BOM / Web APIs | `window`, `location`, `history`, `localStorage` | navegador |

No Node não há `window` nem `document`; o objeto global é `global`, e `globalThis` (ES2020) funciona nos dois ([[wiki/entities/nodejs]]).

O DOM é árvore porque seus nós têm pai e filhos. `window.location.href` é só acesso encadeado a propriedades, não um caminho na árvore.

## No FrontPUSH

Em [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]], [[wiki/entities/nasser|Násser]] põe `window` como "a árvore maior, que engloba tudo", com `location` (URL, que ele chama de metadados) e `document` dentro. A hierarquia de objetos está certa; chamar isso de "árvore DOM" mistura o BOM com o documento.

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], `resize` e `keydown` só funcionam no `window`: "quando não tem nada, ele está referenciando o objeto principal e maior de todos, que é o window" (o `addEventListener` sem prefixo é `window.addEventListener`).

## window.name e o global do navegador (JavaScript Ninja, semana 15, vídeo 01)

Em [[wiki/sources/javascript-ninja-js-no-browser]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] usa uma variável global chamada `name` para mostrar dois scripts dividindo o global. `[external]` Num script clássico, `var name` no topo não cria variável nova: escreve em `window.name`, o nome da aba, que converte para string e persiste entre recarregamentos da mesma página ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/name)). Por isso o valor antigo continuou aparecendo depois de apagado. Outros nomes que já existem em `window` (`status`, `top`, `location`) dão surpresas parecidas.

## O objeto global e o this (JavaScript Ninja, semana 15, vídeo 02)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], "tudo aquilo que eu consigo acessar sem uma referência [a] qualquer tipo de objeto vem basicamente desse objeto global", inclusive o construtor `Array`. `this` numa função solta é o `window` (`myFunction() === window`), fora do modo estrito ([[wiki/concepts/this-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], o `this` de uma função solta é o `window` no modo normal, e um construtor sem `new` cria `window.name`, `window.lastName` e `window.age`. O `name` que já mostrava "Fernando" antes da demo é o `window.name` persistente da semana 15. Com `'use strict'`, `this` vira `undefined` e nada vai para o `window` ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], `window` é "referência à janela aqui do navegador", com "várias propriedades, vários métodos, vários objetos pendurados nele". Três usos na aula: passar `window` como parâmetro da [[wiki/concepts/iife|IIFE]]; os métodos `alert` e `prompt` ([[wiki/concepts/alert-confirm-prompt]]); e o acesso sem prefixo ("o JavaScript vai entender que eu estou tentando puxar aquela propriedade de window"). `[external]` O inverso não vale sempre: `let`, `const` e `class` no topo de um script são globais, mas não viram propriedade de `window` (verificado no Node 22 com `vm.runInThisContext`: `var gv` aparece em `globalThis`, `let gl` não).

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], "window, ele representa então a janela do browser em si", e dele sai `document`: `window.document`, `document` e o `document` "sem o window" são o mesmo objeto (verificado no navegador: `window.document === document`). É a ponte entre o BOM e o [[wiki/concepts/dom]].

## No JavaScript Ninja, semana 21, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout]], `setTimeout` "na verdade [...] é um método de window", chamado sem o prefixo como os outros globais. No Node, `setTimeout` também é global, mas devolve um objeto `Timeout` em vez de um número ([[wiki/concepts/settimeout-e-setinterval]]).

## No JavaScript Ninja, semana 21, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]], o `id` "cria uma global [...] uma referência àquele elemento", motivo para não usá-lo como gancho do JavaScript (mostrado na próxima aula). Verificado no Chromium do app: `<p id="paragrafo">` vira `window.paragrafo`, o mesmo nó do `getElementById`. É o acesso por nome do `window`, legado do HTML; qualquer variável global com o mesmo nome o esconde.

## No JavaScript Ninja, semana 29, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]], `window` é o canal entre arquivos: a lib termina com `window.DOM = DOM` ("estou criando uma propriedade do meu objeto") e o consumidor recebe `window.DOM` como parâmetro da IIFE. `window` e `document` também podem entrar como parâmetros da lib, "até para manter boas práticas". No vídeo 02, `window.app = app()` ([[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]).

## Key sources

- [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]]: FrontPUSH, JavaScript aula 08: window, location e document
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: resize e keydown no window
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: var name no topo escreve em window.name, que sobrevive ao reload
- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: this de função solta é window; Array e o resto pendurados nele
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: this solto = window; construtor sem new cria window.name
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: window como parâmetro da IIFE; alert e prompt; global sem prefixo
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: window.document e o DOM; confirm
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: setTimeout como método de window
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: id vira propriedade do window
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: window.DOM como ponte entre arquivos
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: window.app = app()
