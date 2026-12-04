---
type: concept
title: "Eventos inline (atributo onclick, propriedade on-evento e javascript: no href)"
aliases: ["onclick", "evento inline", "eventos inline", "script inline", "inline event handler", "event handler property", "element.onclick", "atributo onclick"]
date_created: 2026-12-02
date_updated: 2026-12-04
source_count: 4
tags: [javascript, html, dom, eventos, onclick, inline, csp, separacao-de-responsabilidades]
skill: lang-dynamic
status: stub
---

# Eventos inline

Três formas antigas de ligar código a um evento, anteriores ao `addEventListener` ([[wiki/concepts/event-listener-javascript]]):

| Forma | Exemplo | Quantos por evento |
|---|---|---|
| Atributo HTML | `<a onclick="boom()">` | um |
| Propriedade do elemento | `link.onclick = boom` | um (atribuição sobrescreve) |
| URL `javascript:` | `<a href="javascript:boom()">` | não é evento: roda no lugar da navegação |

## Comportamento

- O handler roda **antes** da ação padrão. No atributo, `return false` cancela a ação; no listener, `event.preventDefault()` ([[wiki/concepts/propagacao-de-eventos-dom]]).
- A propriedade guarda **uma** função: a segunda atribuição troca a primeira. `addEventListener` acumula. Verificado no Chrome 156: os dois convivem no mesmo elemento (um listener e duas atribuições de `onclick` deram `h,2`); remove-se com `el.onclick = null`.
- O atributo é texto avaliado como corpo de função, com `this` apontando para o elemento e acesso a globais. Por isso só enxerga funções globais.

## Por que evitar

- **Separação de responsabilidades:** JavaScript espalhado no HTML ([[wiki/concepts/separacao-de-responsabilidades]]).
- **Segurança:** uma [[wiki/concepts/csp|Content Security Policy]] sem `'unsafe-inline'` bloqueia atributos `on*` e URLs `javascript:` `[external]` (https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/script-src).
- **Um handler só** na propriedade; sem `capture`, `once`, `passive` ou `signal`.

Frameworks escrevem `onClick` no template (React, Vue `@click`), mas compilam para listeners; não é o atributo inline do HTML.

## No JavaScript Ninja, semana 25, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], `href="javascript:boom()"` e `<a onclick="boom()">` aparecem como coisas que "o HTML permite fazer [...] mas não significa que você vai utilizar". Com `onclick` e `href` para um site, o alert sai e depois o link navega. A boa prática é o arquivo externo com `<script src>`. Ver também [[wiki/concepts/operador-void-javascript]].

## No JavaScript Ninja, semana 25, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]], `link.onclick = fn` é o jeito "antigo": com dois, só o segundo dispara, porque "eu estou sobrescrevendo o evento". O `addEventListener` não atribui, "executa um método" e enfileira.

## No JavaScript Ninja, semana 31, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]], o atributo inline vira vetor de ataque: `<img src="x" onerror="...">` posto pelo `innerHTML` executa, enquanto `<script>` não ([[wiki/concepts/xss]]).

## Key sources

- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: javascript: no href e onclick inline
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: a propriedade onclick sobrescreve
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: onerror inline como vetor de XSS

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

No HTML é `onclick`; no JSX, `onClick` com C maiúsculo, recebendo uma referência de função, não uma string ([[wiki/sources/react-the-complete-guide-modulo-03-14-tratando-eventos]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-14-tratando-eventos]]
