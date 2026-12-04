---
type: concept
title: "classList (JavaScript)"
aliases: ["classList", "classList.toggle", "classList.add", "classList.remove"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 6
tags: [javascript, dom, css, frontend]
skill: tech-mentor-frontend
status: stub
---

# classList (JavaScript)

`elemento.classList` é a lista de classes do elemento, com `add`, `remove`, `toggle` (tira a classe se tiver, põe se não tiver; devolve `true` ou `false`), `contains` e `replace`. É o jeito comum de o JavaScript mudar o visual: a regra fica no CSS, e o script só troca a classe. Ver [[wiki/concepts/dom]].

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] usa o `classList` duas vezes:
- **Itens de coleta:** `itemLi.classList.toggle("selected")`. "Ele olha lá o elemento [...] Existe a selected? [...] Então eu vou remover."
- **Modal:** `classList.remove("hide")` para abrir e `add("hide")` para fechar, "diferente só pra gente poder trabalhar com essas ideias".

Mayk pronuncia "togo" e soletra "t-o-g-g-l-e". Ver [[wiki/concepts/modal]].

Em [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]], `classList` é "likeArray, porque não é exatamente um array" e devolve um `DOMTokenList`; com duas classes, `classList[0]` e `[1]`. Tem `add`, `remove`, `toggle`, `contains` e `forEach`, mas não `map` (usar `Array.from`).

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], `classList.toggle('red')` no clique, com `transition: 1s ease`, "o que eu faço demais quando eu desenho [...] os menus hambúrgueres". No teclado, `toggle` de `red`, `blue` e `green` acumula classes; trocar pede `remove` ou `replace`.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-atributos]], a troca de classe é por `className = 'ross'`, que apaga a classe `main`. `[external]` `classList.add`/`remove`/`toggle` mexem numa classe só; `main.classList` é um `DOMTokenList` (verificado).

## No JavaScript Ninja, semana 30 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], `classList` é a saída para não estilizar pelo `style`: as regras ficam em `.container`, `.blue` e `.red`, e o script usa `contains` ("vai retornar true"/"false"), `add`, `remove` e `toggle` no clique ("se a classe blue já existir no elemento, ele remove. Se não existir, ele coloca"). "Funciona como um array" (`[external]` é um `DOMTokenList`).

## Key sources

- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: `toggle("selected")` nos itens; `add`/`remove("hide")` no modal
- [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]]: FrontPUSH, JavaScript aula 08: DOMTokenList "like array"
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: toggle no clique e no teclado
- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: className substitui todas as classes
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: contains, add, remove e toggle no clique

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

No React, o equivalente declarativo é montar a string de `className` (array + `join(' ')`) ([[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]], [[wiki/concepts/classname-dinamico-react]]).
