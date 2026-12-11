---
type: entity
title: "MDN Web Docs"
aliases: ["MDN", "Mozilla Developer Network", "MDN da Firefox", "developer.mozilla.org"]
date_created: 2026-11-16
date_updated: 2026-12-11
source_count: 29
tags: [documentacao, web, html, css, javascript, referencia, mozilla]
skill: tech-mentor-frontend
status: stub
---

# MDN Web Docs

Documentação de referência de HTML, CSS, JavaScript e APIs do navegador, em developer.mozilla.org. `[external]` Criada pela Mozilla; hoje mantida pela Mozilla com o Open Web Docs e outros parceiros. Cada página traz uma tabela de compatibilidade e, desde 2023, o selo Baseline ([[wiki/concepts/compatibilidade-entre-navegadores]]).

Em [[wiki/sources/frontpush-o-que-e-html-linguagem-de-marcacao-tags-semantica]], [[wiki/entities/nasser|Násser]] a indica como "o próprio MDN da Firefox [...] uma página muito boa para poder a gente entender essas coisas", ao lado do "W3C" ([[wiki/entities/w3c]]). É a fonte de quase todos os `[external]` das páginas de front-end desta wiki.

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] indica a MDN ("developer Mozilla org") para a lista de palavras reservadas de JavaScript, com o link na descrição do vídeo ([[wiki/concepts/identificadores-javascript]]).

## No JavaScript Ninja, semana 25 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], a MDN é "praticamente a documentação completa de JavaScript", e a página de referência de eventos (tabela com tipo e especificação: `abort`, `afterprint`, eventos de animação) é o material para treinar a semana; em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], é onde procurar o `useCapture` do `addEventListener`. A tabela por especificação foi reorganizada depois: hoje cada evento tem página por interface `[external]`.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

A aula usa o Can I Use para suporte; `[external]` a seção "Browser compatibility" de cada página da MDN mostra os mesmos dados (precisão em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]).

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]], a MDN é onde procurar "os tipos de erro" e "vários tipos de exceções" do JavaScript (`Error`, `SyntaxError`, `TypeError`...).

## No JavaScript Ninja, aula bônus

Em [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] indica a página da MDN de recursos depreciados e obsoletos do JavaScript para consultar "de vez em quando", com o exemplo das propriedades estáticas de `RegExp`.

## Key sources

- [[wiki/sources/frontpush-o-que-e-html-linguagem-de-marcacao-tags-semantica]]: indicada para estudar HTML
- [[wiki/sources/frontpush-seletores-css-filho-irmao-atributo-nth-child-pseudo-elements]]: lista de seletores ("MDN Firefox") e o recado de "sempre estar perto da documentação"
- [[wiki/sources/frontpush-conclusao-modulo-css-estilo-layout-animacao-documentacao]]: "seletores na MDN" como caminho para tirar dúvida
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: lista de palavras reservadas
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: referência das precisões sobre âncoras, `?` preguiçoso, `(?:)` e `\k<nome>` (Assertions, Quantifiers, Groups and backreferences)
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: referência das precisões sobre `match`, `search`, `split`, `matchAll` e `replaceAll`
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: referência das precisões sobre `RegExp`, `test`, `exec`, `lastIndex` e escapes de string
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: referência das precisões sobre `with`, `Window.prompt`, `alert` e globais fora de `window`
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: referência das precisões sobre `confirm`, `getElementById`, HTMLCollection e NodeList
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: JavaScript Ninja, semana 20, vídeo 03: referência das precisões sobre `getElementsByName`, `querySelectorAll` e NodeList
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: referência das precisões sobre `value`, eventos `click`/`submit`, `preventDefault` e captura
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: referência das precisões sobre o modelo de execução (tasks, event loop na thread principal)
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: referência das precisões sobre o atraso mínimo dos timers e o setInterval
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: referência das precisões sobre ids de timer compartilhados e acesso por nome no window
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: JavaScript Ninja, semana 22, vídeo 01: referência das precisões sobre Function.length, name e toString
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: JavaScript Ninja, semana 22, vídeo 02: referência das precisões sobre call/apply com null e spread
- [[wiki/sources/javascript-ninja-prototype]]: JavaScript Ninja, semana 22, vídeo 03: referência das precisões sobre a cadeia de protótipos
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: referência das precisões sobre array-like e NodeList.forEach
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: referência das precisões sobre Call Stack e this na pausa
- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: referência das precisões sobre a instrução debugger
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: referência das precisões sobre console.time, timeLog e console.table
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: a referência de eventos indicada na aula
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: addEventListener e useCapture na MDN
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: compatibilidade na MDN (precisão)
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
- [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]]: JavaScript Ninja, aula bônus, vídeo 01: página de recursos depreciados e obsoletos

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

No módulo 02 de [[wiki/entities/react-the-complete-guide]], Max manda consultar a "Mozilla Developer Network" para os métodos de array ([[wiki/sources/react-the-complete-guide-modulo-02-10-funcoes-de-array]]); o PDF de resumo linka o MDN em `let`, `const` e arrow functions ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-10-funcoes-de-array]]
- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]

## Guia de Segurança: CSRF

A seção Security da MDN tem guias de ataque, não só referência de API. O de CSRF foi ingerido em [[wiki/sources/csrf-mdn-web-docs]] (criado em 2025-03-21, alterado em 2026-09-29): três defesas principais e `SameSite` como camada extra. Várias páginas de segurança da wiki citavam a MDN como `[external]`; [[wiki/concepts/samesite-cookie]] agora tem fonte primária ingerida.

### Key sources (adição 2026-12-11)

- [[wiki/sources/csrf-mdn-web-docs]]: guia de CSRF da seção Security
