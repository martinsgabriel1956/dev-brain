---
type: concept
title: "HTMLCollection e NodeList"
aliases: ["HTMLCollection", "NodeList", "coleção viva", "live collection", "coleção estática", "getElementsByClassName", "getElementsByTagName", "getElementsByName"]
date_created: 2026-12-01
date_updated: 2026-12-02
source_count: 6
tags: [javascript, dom, htmlcollection, nodelist, array-like, navegador, frontend]
skill: lang-dynamic
status: stub
---

# HTMLCollection e NodeList

As duas listas que os métodos de busca do [[wiki/concepts/dom]] devolvem. Nenhuma é array: as duas são array-like (`length` e índices), como o [[wiki/concepts/arguments-javascript|arguments]]. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection

| | HTMLCollection | NodeList |
|---|---|---|
| Quem devolve | `getElementsByClassName`, `getElementsByTagName`, `children`, `form.elements` | `querySelectorAll` (estática), `getElementsByName` e `childNodes` (vivas) |
| Contém | só elementos | qualquer nó (texto e comentário também, no `childNodes`) |
| Atualiza com o DOM | sim (viva) | `querySelectorAll`: não; `getElementsByName` e `childNodes`: sim |
| `forEach` | não | sim |
| `for...of`, `item(i)`, `[i]` | sim | sim |

Verificado no navegador do app (Chromium): `getElementsByClassName('my-link')` com 4 elementos passa a 5 depois de inserir um `span.my-link`, enquanto o `querySelectorAll('.my-link')` tirado antes fica em 4; `typeof colecao.forEach` é `'undefined'` na HTMLCollection e `'function'` na NodeList; `Array.isArray` é `false` nas duas.

## Armadilhas

- **Remover dentro do laço:** numa coleção viva, `for (i = 0; i < c.length; i++) c[i].remove()` pula um a cada volta, porque a lista encolhe. Percorrer de trás para frente, ou converter antes.
- **Chamar método de array:** `c.map` não existe. Converter com `Array.from(c)` ou `[...c]` (ES2015), ou `Array.prototype.slice.call(c)` (ES5) ([[wiki/concepts/metodos-de-array-javascript]]).
- **Aplicar a todos sem laço:** `c.classList` e `c.addEventListener` não existem na lista, só em cada elemento.

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], `getElementsByClassName` "vai me gerar um array, tecnicamente falando. Ele não é um array, ele é uma HTMLCollection", que "funciona como array e como arguments": dá para "iterar eles com for", mas não tem métodos de array. `getElementsByTagName` traz "aquela mesma HTMLCollection", mesmo com um item só. Converter para array fica para depois. `[external]` A aula não fala de coleção viva nem de NodeList.

## No JavaScript Ninja, semana 20, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]], os três `getElementsBy*` são "dinâmicos": com um input novo na página, `$inputs.length` vai de 2 a 3 sem nova atribuição, o que a aula chama de "efeito colateral". `querySelector`/`querySelectorAll` são "estáticos": continua 2 até reatribuir. A partir daí o curso usa só os dois. Verificado no navegador: `getElementsByName` devolve **NodeList** viva (a aula diz HTMLCollection), e `querySelectorAll` NodeList estática.

## No JavaScript Ninja, semana 22, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], o resultado de `document.querySelectorAll` entra como exemplo de [[wiki/concepts/array-like-javascript|array-like]] que "não herda daquele Array.prototype". `[external]` O `NodeList` tem `forEach` nativo nos navegadores atuais; `map`/`filter`/`reduce` exigem `Array.from` ou `call`.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]], `main.childNodes` é a primeira NodeList com texto: sete itens para três elementos, por causa das quebras de linha. Em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]], `children` traz só elementos, "por isso ela é chamada uma HTMLCollection", e `childElementCount` é igual a `children.length`. Verificado: guardada a NodeList do `childNodes`, inserir um nó leva o `length` de 7 a 8 ([[wiki/concepts/travessia-do-dom]]).

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], a NodeList de `querySelectorAll('div')` vira array com `Array.prototype.slice.call(divs)`; `divs === divsCopy` dá false. `[external]` A cópia é estática: não acompanha mudanças no DOM.

## Key sources

- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: getElementsByClassName/TagName devolvem HTMLCollection array-like
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: JavaScript Ninja, semana 20, vídeo 03: getElementsBy* dinâmicos × querySelectorAll estático; getElementsByName é NodeList viva
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: querySelectorAll como array-like
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: childNodes como NodeList viva com nós de texto
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: children como HTMLCollection
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: slice.call copia a NodeList do querySelectorAll
