---
type: concept
title: "innerHTML (e textContent, outerHTML)"
aliases: ["innerHTML", "element.innerHTML", "textContent", "outerHTML", "innerHTML +=", "setHTML"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 3
tags: [javascript, dom, innerhtml, textcontent, outerhtml, xss, getter-setter]
skill: lang-dynamic
status: draft
---

# innerHTML (e textContent, outerHTML)

## TL;DR

`el.innerHTML` é uma propriedade de acesso ([[wiki/concepts/getter-e-setter-javascript|getter e setter]]) de todo elemento. Lida, devolve o conteúdo do elemento serializado como string HTML. Atribuída, analisa a string como HTML e troca todos os filhos pelo resultado. É o atalho de uma linha para o trio `createElement` + `textContent` + `appendChild` ([[wiki/concepts/criacao-de-elementos-dom]]) e, pelo mesmo motivo, a porta clássica de [[wiki/concepts/xss|XSS]] quando a string vem do usuário.

## Família

| Propriedade | Lida | Atribuída |
|---|---|---|
| `innerHTML` | HTML dos filhos, serializado | string vira nós (parser de HTML) |
| `outerHTML` | HTML do próprio elemento, com a tag | o elemento inteiro é substituído |
| `textContent` | texto de todos os descendentes | um único nó de texto, literal |

[[wiki/concepts/insertadjacenthtml|insertAdjacentHTML]] usa o mesmo parser sem apagar o que existe.

## Armadilhas

- **`+=` recria tudo.** `el.innerHTML += x` serializa, concatena e reanalisa: os nós antigos morrem com seus listeners, foco e valores digitados. Para acrescentar, `insertAdjacentHTML('beforeend', x)`. Verificado no Chrome 156: o listener some com `+=` e sobrevive com `insertAdjacentHTML` ([[wiki/sources/javascript-ninja-innerhtml]]).
- **`<script>` não executa, `onerror` sim.** Scripts inseridos pelo parser de fragmento não rodam (regra do HTML Standard); atributos de evento rodam. `<img src="x" onerror="...">` basta para executar código ([[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]).
- **O getter normaliza.** O que se lê é a serialização do DOM, não a string que foi escrita.
- **`outerHTML` copia.** Inserir `el.outerHTML` em outro lugar cria um clone por texto, sem listeners ([[wiki/sources/javascript-ninja-insertadjacenthtml]]).

## Como usar com dado de fora

1. Texto puro: `textContent` ou `createTextNode` (nada é interpretado).
2. HTML do usuário: sanitizar com allowlist. DOMPurify, ou `el.setHTML(str)` da Sanitizer API (existe no Chrome 156; tirou `onclick`, `<img onerror>` e `<script>` no teste da wiki).
3. Defesa extra: [[wiki/concepts/csp|CSP]] sem `'unsafe-inline'` e Trusted Types `[external]`.
4. Validar no back-end também ([[wiki/concepts/validacao-de-entrada]], [[wiki/concepts/confiar-no-frontend]]).

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml]], "essa propriedade innerHTML é um getter e um setter": lida, devolve string; atribuída, "transforma aquela stringzinha [...] em um elemento HTML". O `textContent` mostra as tags literais. O `+=` aparece como jeito de manter o conteúdo, sem o aviso de que recria os nós. Em [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]], a entrada de um `textarea` vai para o `innerHTML` e um `onerror` apaga o `body`; o `<script>` não roda. Conclusão: "você nunca deve confiar no que o usuário vai entrar no seu site". Em [[wiki/sources/javascript-ninja-insertadjacenthtml]], o `outerHTML` aparece pelo `console.dir` como "a representação string desse elemento".

## Key sources

- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: getter e setter, textContent, +=
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: img onerror, script não executa
- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: outerHTML como string do elemento
