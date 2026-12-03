---
type: concept
title: "Criar e inserir elementos no DOM (createElement, appendChild, append)"
aliases: ["createElement", "createTextNode", "appendChild", "append", "setAttribute", "textContent", "DocumentFragment", "remove", "criar elementos com JavaScript", "insertBefore", "cloneNode", "removeChild", "replaceChild", "hasChildNodes", "mover nó no DOM"]
date_created: 2026-11-16
date_updated: 2026-12-03
source_count: 7
tags: [javascript, dom, createelement, appendchild, setattribute, textcontent, xss]
skill: lang-dynamic
status: stub
---

# Criar e inserir elementos no DOM

APIs do [[wiki/concepts/dom]] para montar HTML pelo JavaScript. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement

```js
const link = document.createElement('a')       // nasce sem atributos
link.href = 'https://frontpush.com.br'         // ou link.setAttribute('href', ...)
link.textContent = 'acessar o FrontPUSH'        // ou link.appendChild(document.createTextNode(...))
document.querySelector('#app').append(link)     // ou appendChild(link)
```

## Peças

- `document.createElement(tag)`: cria o elemento, ainda fora da página.
- `setAttribute(nome, valor)` / propriedades (`el.href`, `el.id`, `el.className`); `classList` para classes ([[wiki/concepts/classlist-javascript]]).
- `textContent` para texto (seguro); `createTextNode` é a forma longa.
- `pai.appendChild(filho)` (um nó, devolve o filho); `pai.append(...nós ou strings)`; `prepend`, `before`, `after`, `insertAdjacentElement`.
- `el.remove()` e `pai.replaceChildren(...)` para tirar ou trocar.
- `DocumentFragment` (ou montar tudo antes de anexar) para inserir muitos nós com um só recálculo de layout ([[wiki/concepts/reflow-layout]]).

## innerHTML

`el.innerHTML = '<a href="...">x</a>'` é mais curto, mas interpreta o texto como HTML: com dados do usuário, abre [[wiki/concepts/xss]]. Use `createElement` + `textContent` para conteúdo de fora; se precisar de HTML, sanitize antes.

## Relação com frameworks

React, Vue e afins usam essas mesmas APIs por baixo, mas decidem o que mudar comparando árvores ([[wiki/concepts/virtual-dom]]) e montam tudo dentro de um nó raiz (`#root` no create-react-app, `#app` no Vue) ([[wiki/concepts/single-page-application]]).

## No FrontPUSH

Em [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]], [[wiki/entities/nasser|Násser]] cria um `<a>` com `createElement`, põe o `href` com `setAttribute`, o texto com `createTextNode` + `appendChild` e anexa o link pronto a `div#app`, "assim como é feito na framework".

## Mover, clonar, trocar e remover

- `pai.appendChild(no)` e `pai.insertBefore(novo, ref)` **movem** um nó que já está na página: um nó só tem um lugar. `insertBefore(novo, null)` anexa no fim.
- `no.cloneNode(true)` copia com descendentes; `cloneNode(false)` (o padrão) só o elemento. Listeners de `addEventListener` não vão junto ([[wiki/concepts/event-listener-javascript]]); `id` fica duplicado.
- `pai.removeChild(filho)` e `pai.replaceChild(novo, antigo)` devolvem o nó tirado. No `replaceChild`, o novo vem primeiro; trocar a ordem lança `NotFoundError`.
- `no.hasChildNodes()` conta texto em branco; para elementos, `childElementCount`.
- Equivalentes modernos: `append`, `prepend`, `before`, `after`, `replaceWith`, `remove`.

Tudo verificado no Chrome 156 ([[wiki/sources/javascript-ninja-dom-metodos-parte-1]], [[wiki/sources/javascript-ninja-dom-metodos-parte-2]]).

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-metodos-parte-1]], `appendChild` com um `header` existente "move" ele para o fim do `main-content`; `insertBefore` põe antes do `firstChild`; `cloneNode(true)` faz dois headers e `false` traz "a casca"; `hasChildNodes`. Em [[wiki/sources/javascript-ninja-dom-metodos-parte-2]], `removeChild` tira o `h1`, `replaceChild` troca o footer pelo header (ou pelo clone), e `createTextNode`/`createElement` montam um `p` "antes mesmo de ele entrar no DOM".

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml]], o trio `createElement` + `textContent` + anexar vira "uma única linha" com [[wiki/concepts/innerhtml|innerHTML]]. Em [[wiki/sources/javascript-ninja-insertadjacenthtml]], `afterbegin` é comparado ao `insertBefore` com o `firstChild`. Para inserir nós prontos, `insertAdjacentElement` e `before`/`after`/`prepend`/`append`; `outerHTML` copia por texto e perde listeners.

## Key sources

- [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]]: FrontPUSH, JavaScript aula 09: createElement, setAttribute, createTextNode, appendChild
- [[wiki/sources/frontpush-conceitos-gerais-react-interface-dinamica-spa-virtual-dom-jsx]]: FrontPUSH, React aula 03: "Tudo é o JS que faz", com createElement e .style como ponte para o React
- [[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]]: FrontPUSH, React aula 06: React.createElement × document.createElement
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: appendChild, insertBefore, cloneNode, hasChildNodes
- [[wiki/sources/javascript-ninja-dom-metodos-parte-2]]: JavaScript Ninja, semana 26, vídeo 05: removeChild, replaceChild, createTextNode, createElement
- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: innerHTML como atalho do createElement
- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: insertAdjacentHTML × insertBefore; outerHTML
