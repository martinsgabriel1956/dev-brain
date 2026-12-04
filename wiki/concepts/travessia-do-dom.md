---
type: concept
title: "Travessia do DOM (parentNode, childNodes, children, siblings)"
aliases: ["percorrer o DOM", "DOM traversal", "parentNode", "childNodes", "children", "firstChild", "lastChild", "nextSibling", "previousSibling", "firstElementChild", "lastElementChild", "nextElementSibling", "previousElementSibling", "childElementCount", "parentElement", "nós de texto em branco", "whitespace text nodes"]
date_created: 2026-12-02
date_updated: 2026-12-04
source_count: 5
tags: [javascript, dom, travessia-do-dom, nodelist, htmlcollection, no-de-texto, es5]
skill: lang-dynamic
status: stub
---

# Travessia do DOM

Andar pela árvore do [[wiki/concepts/dom]] a partir de um nó já selecionado: para cima, para baixo e para os lados. Há dois jogos de propriedades: um que vê **todos os nós** (texto e comentário incluídos) e outro que vê **só elementos**. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Node

| Direção | Todos os nós (`Node`) | Só elementos |
|---|---|---|
| Pai | `parentNode` | `parentElement` |
| Filhos | `childNodes` (NodeList viva) | `children` (HTMLCollection viva) |
| Primeiro / último | `firstChild` / `lastChild` | `firstElementChild` / `lastElementChild` |
| Irmãos | `nextSibling` / `previousSibling` | `nextElementSibling` / `previousElementSibling` |
| Quantos | `childNodes.length` | `childElementCount` (= `children.length`) |
| Tem filhos? | `hasChildNodes()` | `childElementCount > 0` |

Na ponta, sem vizinho, todas devolvem `null`.

## A armadilha do espaço em branco

A indentação do HTML vira nó de texto. Com

```html
<main>
  <header>...</header>
  <section>...</section>
  <footer>...</footer>
</main>
```

`main.childNodes.length` é 7 (quatro textos com quebra de linha mais três elementos) e `main.firstChild` é `#text` com valor `"\n  "`. A coluna "só elementos" ignora isso: `main.firstElementChild` é o `header` e `childElementCount` é 3. Verificado no Chrome 156 ([[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]).

Colar as tags para "consertar" funciona, mas quebra na próxima formatação do arquivo. Use as propriedades de elemento, ou filtre por [[wiki/concepts/tipos-de-no-dom|nodeType]].

## Encadear

Cada propriedade devolve um nó, então dá para encadear: `secao.firstChild.nextSibling.nodeValue`. Encadeamento longo depende da marcação exata; `closest(seletor)` (para cima) e `querySelector` dentro do nó (para baixo) resistem melhor a mudanças `[external]`.

## Viva

`childNodes` e `children` acompanham a árvore: guardada a lista, inserir um filho aumenta o `length` sem nova consulta (verificado: 7 → 8). Ver [[wiki/concepts/htmlcollection-e-nodelist]].

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]], `parentNode`, `childNodes` (a NodeList [[wiki/concepts/array-like-javascript|array-like]] com sete filhos, "cuidado com isso"), `firstChild`, `lastChild`, `nextSibling` e `previousSibling`, mostrando como o espaço entre as tags muda o resultado. Em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]], a coluna de elementos: `children` ("não é padronizada", diz a aula; hoje é, no DOM Standard), `firstElementChild`, `lastElementChild`, `nextElementSibling`, `previousElementSibling` e `childElementCount`. Em [[wiki/sources/javascript-ninja-dom-metodos-parte-1]], `hasChildNodes()` dá `true` com texto dentro.

## Key sources

- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: parentNode, childNodes, first/lastChild, siblings; o texto em branco
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: encadear firstChild.nextSibling.nodeValue
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: children e as propriedades só de elementos
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: hasChildNodes

## No React: The Complete Guide (Maximilian Schwarzmüller)

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] usa a fragilidade da travessia como motivo para o React: se a estrutura do HTML muda, "há chances de que vá precisar mudar a forma como selecionou seus elementos, porque usou querySelector" ([[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]
