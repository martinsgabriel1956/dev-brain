---
type: concept
title: "Tipos de nó no DOM (nodeType, nodeName, nodeValue)"
aliases: ["nodeType", "nodeName", "nodeValue", "Node.ELEMENT_NODE", "Node.TEXT_NODE", "Node.COMMENT_NODE", "nó de texto", "nó de comentário", "text node", "comment node"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 2
tags: [javascript, dom, nodetype, nodename, nodevalue, no-de-texto, comentario-html, es5]
skill: lang-dynamic
status: stub
---

# Tipos de nó no DOM

Nem todo nó do [[wiki/concepts/dom]] é elemento. Três propriedades de `Node` dizem o que ele é. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeType

| Nó | `nodeType` | Constante | `nodeName` | `nodeValue` |
|---|---|---|---|---|
| Elemento | 1 | `Node.ELEMENT_NODE` | tag em maiúsculas (`SECTION`) | `null` |
| Texto | 3 | `Node.TEXT_NODE` | `#text` | o texto |
| Comentário | 8 | `Node.COMMENT_NODE` | `#comment` | o texto do comentário |
| Documento | 9 | `Node.DOCUMENT_NODE` | `#document` | `null` |
| Doctype | 10 | `Node.DOCUMENT_TYPE_NODE` | `html` | `null` |
| Fragmento | 11 | `Node.DOCUMENT_FRAGMENT_NODE` | `#document-fragment` | `null` |

Todos os valores da tabela, exceto o `nodeName` do fragmento, foram verificados no Chrome 156 ([[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]).

## Uso

- **Filtrar nós:** `Array.prototype.filter.call(el.childNodes, function (n) { return n.nodeType === Node.ELEMENT_NODE })` faz à mão o que `children` já faz ([[wiki/concepts/travessia-do-dom]]).
- **Compare com a constante, não com o número.** O conselho da aula ("colocar esses valores em variáveis") já está pronto no navegador ([[wiki/concepts/naming]]).
- **`nodeValue` só serve para texto e comentário.** Para o texto de um elemento, `textContent`. Comentários são nós de verdade: aparecem no `childNodes` e podem ser lidos e trocados pela API.
- **`nodeName` × `tagName`:** em elementos são iguais; `tagName` só existe em elementos. `localName` dá a tag em minúsculas.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]], os números (documento 9, elemento 1, texto 3, comentário 8, fragmento 11), o `nodeValue` de um comentário HTML lido com `firstChild.nextSibling.nodeValue` e o `nodeName` "segue o nome da tag". Em [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]], o primeiro filho do `main` é um nó de texto que contém "simplesmente o enter apertado".

## Key sources

- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: nodeType, nodeValue, nodeName
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: o nó de texto com a quebra de linha
