---
type: concept
title: "DOMContentLoaded e load: quando a página está pronta"
aliases: ["DOMContentLoaded", "window load", "evento load", "onload", "window.onload", "document.readyState", "readyState", "afterDOMContentLoaded"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
tags: [javascript, dom, eventos, domcontentloaded, load, carregamento-de-scripts, critical-rendering-path, es5]
skill: lang-dynamic
status: stub
---

# DOMContentLoaded e load

Dois eventos marcam o fim do carregamento da página, em momentos diferentes. `[external]` https://html.spec.whatwg.org/multipage/parsing.html#the-end, https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event, https://developer.mozilla.org/en-US/docs/Web/API/Window/load_event

| | `DOMContentLoaded` | `load` |
|---|---|---|
| Quem dispara | `document` (sobe até o `window`) | `window` |
| Quando | o HTML foi lido inteiro e os scripts `defer` e módulos rodaram | tudo o que a página pediu terminou: imagens, CSS, iframes, scripts `async` |
| Não espera | imagens, iframes, scripts `async` | o que o código busca depois (`fetch`, XHR, imagens criadas após o evento) |
| Serve para | mexer em elementos que só precisam **existir** | medir tamanho de imagem, esconder um loader, algo que precise de tudo pronto |

```js
document.addEventListener('DOMContentLoaded', init, false);
window.addEventListener('load', afterWindowLoad, false);
```

## Armadilhas

- **Listener tarde demais.** Quem registra o `DOMContentLoaded` depois que ele já disparou nunca é chamado. `[external]` Padrão seguro: `if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();`. Os valores são `'loading'`, `'interactive'` (logo antes do `DOMContentLoaded`) e `'complete'` (logo antes do `load`).
- **`window.onload = fn`** é uma propriedade: uma segunda atribuição apaga a primeira. `addEventListener` acumula ([[wiki/concepts/event-listener-javascript]]).
- **CSS atrasa indiretamente.** Uma folha de estilo não segura o `DOMContentLoaded`, mas um script síncrono depois dela espera o CSS, e o evento espera o script ([[wiki/concepts/critical-rendering-path]]).

## Hoje

`[external]` Com `<script defer>` ou `type="module"` no `head`, o script já roda depois da leitura do HTML e antes do `DOMContentLoaded`; o listener vira desnecessário para esse caso ([[wiki/concepts/carregamento-de-scripts]], [[wiki/concepts/script-async-defer]]). jQuery popularizou o mesmo momento como `$(document).ready`.

## No JavaScript Ninja, semana 27, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]], o script que usa `document.body` vai para o `head` e quebra ("não pode ler a propriedade appendChild de null"). Embrulhado em `afterDOMContentLoaded` e registrado com `doc.addEventListener('DOMContentLoaded', ...)`, funciona: o `DOMContentLoaded` é para quando "eu só preciso que esses elementos existam na tela". Com uma imagem grande, o alert do `DOMContentLoaded` aparece antes da imagem; o do `load` do `window`, depois. A aula diz que o `load` espera tudo "desde que esse carregamento não seja assíncrono"; vale para `fetch`, não para `<script async>`, que também o atrasa.

## Key sources

- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: script no head quebra; DOMContentLoaded no document; load no window espera a imagem
