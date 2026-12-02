---
type: concept
title: "Event listener (addEventListener)"
aliases: ["addEventListener", "removeEventListener", "ouvidor de eventos", "event listener", "event.target", "evento change"]
date_created: 2026-11-16
date_updated: 2026-12-02
source_count: 17
tags: [javascript, dom, eventos, frontend]
skill: tech-mentor-frontend
status: stub
---

# Event listener (addEventListener)

`elemento.addEventListener(tipo, função)` registra uma função que o navegador chama quando o evento acontece no elemento (ou num filho, por *bubbling*). A função recebe um objeto `Event`; `event.target` é o elemento que disparou. Ver [[wiki/concepts/dom]].

## Na NLW #1

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] chama de "ouvidor de eventos", que fica "com o ouvidão ligado". No select de UF ouve `change`; para testar, precisa de uma segunda `option`, porque sem opções não há mudança. A função `getCities` é passada por referência e recebe o evento: `event.target` é o select e `event.target.value` é o id do estado, que entra na URL de municípios do [[wiki/entities/ibge]]. `event.target.options[event.target.selectedIndex].text` dá o nome do estado selecionado.

## Precisões

- Num `select`, `change` dispara quando a seleção muda; `input` dispara a cada alteração em campos de texto `[external]` (https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/change_event).

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] usa `querySelectorAll` + `for...of` para registrar `click` nos seis itens de coleta. Mostra que `event.target` pode ser a `img` ou o `span` filho. A correção é no CSS, com `pointer-events: none` nos filhos. `[external]` `event.currentTarget` (ou `closest('li')`) resolveria no próprio JavaScript (https://developer.mozilla.org/en-US/docs/Web/API/Event/currentTarget). No modal, usa funções anônimas no `click` do botão e do "Fechar".

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]], `document.querySelector('#addTime').addEventListener('click', cloneField)`: o JavaScript na página "é muito voltado à ideia de eventos", e o listener é "um ouvidor de eventos". O botão precisou de `type="button"` para o clique não enviar o formulário.

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], `addEventListener` é descrito como "uma função dentro de outra função". É um método de `EventTarget` que recebe uma função (callback) como argumento.

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], o `addEventListener('click', fn)` é o exemplo de callback que prepara o `forEach`. A aula sugere `e` ("de evento") também como nome do item do array, onde `marca` seria mais claro.

Em [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]], eventos são clique, scroll, arrastar e tecla, e "cada evento desse pode ser adicionado a uma função" que modifica a árvore. A direção é a inversa: a função é registrada como listener do evento de um elemento. Todo elemento tem `addEventListener` porque herda de `EventTarget`.

## No FrontPUSH, módulo de JavaScript, aula 10 (Násser)

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], "tudo que você faz no seu browser é um evento". `addEventListener('click', callback)` com a função nomeada passada por referência ("se eu colocar assim [com parênteses] ela já vai executar"), o objeto `event` (`currentTarget`, `target`, `type`, o extinto `path`), a lista de eventos de mouse e teclado, `classList.toggle` no clique e `event.key` no `keydown`. `keydown` e `resize` não disparam na `div`: o primeiro pede foco, o segundo só existe no `window`. `keypress` está obsoleto; `mousemove` e `scroll` pedem throttle ([[wiki/concepts/propagacao-de-eventos-dom]]).

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], `document.documentElement.addEventListener("mousemove", mouseMove)` loga a posição do mouse. O nome do evento é minúsculo (`"mousemove"`), e o handler pode desestruturar o evento no parâmetro: `function mouseMove({ clientX, clientY })`.

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], a primeira aula de eventos do curso: `elemento.addEventListener('click', callback, false)`, com "três parâmetros" (o tipo, o callback e um `false` "por enquanto"). O callback recebe o objeto de evento (`event` ou `evt`). Exemplos: click no botão com `preventDefault()`, click num input, click no `document` com `alert`. `[external]` O terceiro parâmetro é a captura: verificado no navegador, com listeners no `document` em captura e borbulha e um no input, a ordem é `doc-capture > input > doc-bubble` ([[wiki/concepts/propagacao-de-eventos-dom]]).

## No JavaScript Ninja, semana 21, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-sync-vs-async]], um listener de click no `document` entre dois `console.log` mostra que registrar não executa: o log do callback sai uma vez por clique, depois de "início" e "fim". A aula diz que o listener vai para uma fila numa "segunda thread"; ele fica registrado no elemento, e o navegador enfileira uma task a cada clique.

## No JavaScript Ninja, semana 21, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]], o listener de click num botão "Parar cronômetro" (pego por `[data-js="button"]`) chama `clearTimeout(temporizador)` ou `clearInterval(temporizador)` e para o timer antes da condição de parada.

## No JavaScript Ninja, semana 25 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], o terceiro parâmetro ganha nome: `useCapture` (`false` padrão, `true` para escutar na captura), e a chamada é abstraída numa função `on(element, event, callback)`, à maneira do `.on` do jQuery. Em [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: listeners são cumulativos (dois `click` no mesmo `a` disparam os dois); `removeEventListener` (função `off`) só remove passando **a mesma função**, por isso o callback vai para uma função nomeada (`handleClick`). Verificado no Chrome 156: sem a função, `removeEventListener('click')` lança `TypeError`; o `capture` também precisa bater; a mesma referência registrada duas vezes conta uma. `[external]` `{ once: true }` e `{ signal }` com `AbortController` removem sem guardar a referência. Em [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], `addEventListener` + `preventDefault` é a alternativa ao `javascript:` e ao `onclick` inline ([[wiki/concepts/eventos-inline-html]]).

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-metodos-parte-1]], `cloneNode(true)` copia o `header` com o conteúdo. `[external]` O clone não leva os listeners de `addEventListener`: clicar no `h1` clonado não disparou o handler do original (verificado). Atributos `on*` inline são copiados.

## No JavaScript Ninja, semana 27, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]], o `addEventListener` sai dos elementos: `doc.addEventListener('DOMContentLoaded', afterDOMContentLoaded, false)` no `document` e `window.addEventListener('load', afterWindowLoad, false)`, "da mesma forma [que] um elemento normal" ([[wiki/concepts/domcontentloaded-e-load]]).

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]], o XHR também é alvo de eventos: `ajax.onreadystatechange = function () Ellipsis` (um handler só, como os `on*` da semana 25) ou `ajax.addEventListener('readystatechange', ...)`.

## Key sources

- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: change no select de UF, event.target, selectedIndex
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: click em lista; target x currentTarget; pointer-events
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: botão Novo horário
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: addEventListener como "função dentro de função"
- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: addEventListener como modelo de callback
- [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]]: FrontPUSH, JavaScript aula 08: eventos que modificam a árvore
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: click, event, target, keydown, resize no window
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: mousemove e handler desestruturado
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: addEventListener com três parâmetros; click no botão, no input e no document
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: listener de click no document roda depois do código síncrono
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: click que cancela um timer
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: addEventListener + preventDefault no lugar do inline
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: useCapture e a função on
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: listeners cumulativos, removeEventListener e a função off
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: cloneNode não copia listeners
- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: listeners no document (DOMContentLoaded) e no window (load)
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
