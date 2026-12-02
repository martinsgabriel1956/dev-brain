---
type: concept
title: "Propagação de eventos no DOM (bubbling, target × currentTarget, delegação)"
aliases: ["event bubbling", "useCapture", "bubbling", "capturing", "captura", "target", "currentTarget", "delegação de eventos", "event delegation", "stopPropagation", "preventDefault", "composedPath"]
date_created: 2026-11-16
date_updated: 2026-12-02
source_count: 5
tags: [javascript, dom, eventos, bubbling, delegacao, target, currenttarget]
skill: lang-dynamic
status: stub
---

# Propagação de eventos no DOM

Um evento atravessa a árvore em três fases: **captura** (do `window` até o alvo), **alvo** e **bubbling** (do alvo de volta até o `window`). Por padrão, os listeners rodam no bubbling. `[external]` https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling

## target × currentTarget

```html
<div class="box"><h1>Título</h1></div>
```

```js
box.addEventListener('click', (event) => {
  event.target        // onde o clique aconteceu: o <h1>
  event.currentTarget // quem está escutando: a .box
})
```

Clicando no `h1`, o evento sobe até a `.box` e dispara o listener dela. Numa `function`, `this` é o `currentTarget`; numa arrow, não ([[wiki/concepts/arrow-functions]]).

## Delegação

Um listener no pai atende todos os filhos, inclusive os que entram depois:

```js
lista.addEventListener('click', (e) => {
  const item = e.target.closest('li')
  if (item) item.classList.toggle('feito')
})
```

Menos listeners e nada a religar quando a lista muda ([[wiki/concepts/criacao-de-elementos-dom]]).

## Controle

- `event.stopPropagation()`: para de subir.
- `event.preventDefault()`: cancela a ação padrão (seguir o link, enviar o formulário), não a propagação.
- `addEventListener(tipo, fn, { capture: true })` escuta na captura; `{ once: true }` roda uma vez; `{ passive: true }` promete não chamar `preventDefault` (rolagem mais fluida).
- `event.composedPath()` devolve o caminho; `event.path` era só do Chrome e foi removido.
- Nem todo evento sobe: `focus`, `blur`, `mouseenter` e `mouseleave` não fazem bubbling (`focusin`, `focusout`, `mouseover` e `mouseout` fazem).

Relacionado: [[wiki/concepts/event-listener-javascript]], [[wiki/concepts/dom]].

## No FrontPUSH

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], [[wiki/entities/nasser|Násser]] põe o listener numa `.box` com `h1` e `h3` dentro: `currentTarget` "está sempre retornando a caixa", e `target` "vai nos filhos". Ele não dá nome ao mecanismo; é o bubbling. Também mostra o `event.path`, hoje removido.

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], o `mousemove` é escutado no `document.documentElement`; como o evento sobe por bubbling, `document` ou `window` também receberiam o movimento em qualquer ponto da página.

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], `event.preventDefault()` no click do botão de envio impede o submit e o reload. O terceiro parâmetro do `addEventListener` fica `false` "por enquanto" (é a borbulha; `true` seria a captura). `[external]` A aula diz que "o submit é depois do envio" e por isso usa o click; verificado no navegador, a ordem é `click` e depois `submit`, ambos antes do envio, e `preventDefault()` em qualquer um cancela. Escutar o `submit` do form pega também o Enter num campo.

## No JavaScript Ninja, semana 25, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], com listeners em `div > a > span`, clicar no `a` alerta o `a` e depois a `div`: "o evento propagou". O terceiro parâmetro do `addEventListener` é o `useCapture`: `false` vai do clicado "pra cima", `true` "a partir do pai até chegar no filho". Verificado no Chrome 156, clicando no `span`: `span > a > div` com `false`, `div > a > span` com `true`. A aula trata como dois modos; são fases de um mesmo percurso, e o parâmetro escolhe em qual delas o listener escuta. "Dificilmente você vai usar isso daqui como true"; usos reais: eventos que não borbulham (`focus`/`blur`) e interceptar antes dos filhos.

## No JavaScript Ninja, semana 27, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]], o `false` do `useCapture` segue em `DOMContentLoaded` e `load` "pra manter o padrão"; nesses eventos ele não muda nada.

## Key sources

- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: target × currentTarget numa .box com filhos
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: mousemove no documentElement
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: preventDefault no click; terceiro parâmetro false; click antes de submit
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: useCapture; ordem span > a > div e o inverso com true
- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: useCapture false em DOMContentLoaded e load
