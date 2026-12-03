---
type: concept
title: "insertAdjacentHTML"
aliases: ["insertAdjacentHTML", "beforebegin", "afterbegin", "beforeend", "afterend", "insertAdjacentElement", "insertAdjacentText"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [javascript, dom, insertadjacenthtml, innerhtml, xss]
skill: lang-dynamic
status: stub
---

# insertAdjacentHTML

## TL;DR

`el.insertAdjacentHTML(posicao, html)` analisa uma string HTML, como o [[wiki/concepts/innerhtml|innerHTML]], e insere o resultado numa de quatro posições relativas a `el`, sem tocar no conteúdo que já existe.

```
<!-- beforebegin -->
<p>
  <!-- afterbegin -->
  foo
  <!-- beforeend -->
</p>
<!-- afterend -->
```

- `beforebegin` / `afterend`: irmão anterior / seguinte (exigem que `el` tenha pai).
- `afterbegin` / `beforeend`: primeiro / último filho; equivalem a `insertBefore(x, el.firstChild)` e `appendChild(x)` ([[wiki/concepts/criacao-de-elementos-dom]]).

## Por que usar

- Acrescentar HTML sem `innerHTML +=`, que reanalisa e recria os nós existentes (perde listeners).
- Escolher a posição sem buscar o pai.

## Riscos e família

- Mesmo parser, mesmo risco de [[wiki/concepts/xss|XSS]] que o innerHTML: dado do usuário precisa ser texto ou HTML sanitizado.
- O segundo argumento é string: um elemento vira `"[object HTMLFormElement]"`. Para inserir o nó, `insertAdjacentElement(posicao, el)`; para texto literal, `insertAdjacentText(posicao, str)`. Os métodos modernos `before`, `prepend`, `append`, `after` aceitam nós e strings (strings como texto) `[external]`.

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-insertadjacenthtml]], "ele vai basicamente fazer o que o innerHTML faz. Só que você vai poder escolher uma posição"; demo com `<h1>Meu formulário</h1>` nas quatro posições de um `form`, "exatamente os mesmos problemas do innerHTML", e `form.outerHTML` como saída quando se quer passar um elemento. Verificado no Chrome 156.

## Key sources

- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: as quatro posições; elemento vira string; outerHTML
