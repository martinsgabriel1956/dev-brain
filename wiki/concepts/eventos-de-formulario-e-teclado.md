---
type: concept
title: "Eventos de formulário e de teclado (input, change, keydown, keyup)"
aliases: ["evento input", "evento change", "keydown", "keyup", "keypress", "eventos de teclado", "eventos de formulário"]
date_created: 2026-12-02
date_updated: 2026-12-03
source_count: 2
tags: [javascript, dom, eventos, formulario, teclado, input, change, keydown, keyup]
skill: lang-dynamic
status: stub
---

# Eventos de formulário e de teclado

| Evento | Quando dispara | Repete segurando a tecla? |
|---|---|---|
| `input` | a cada alteração do valor (digitar, colar, autocompletar, ditado) | sim, se o valor muda |
| `change` | `select`, checkbox e radio: na escolha; texto: ao perder o foco com valor alterado | não |
| `keydown` | ao apertar a tecla | sim (`event.repeat === true`) |
| `keyup` | ao soltar a tecla | não |
| `keypress` | obsoleto; use `keydown` | |

`[external]` https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event

## Qual usar

- **Ler o valor de um campo:** `input`. O `keyup` perde colagem com o mouse e autocompletar, e dispara em teclas que não mudam o valor (setas, Shift).
- **Atalhos de teclado:** `keydown` com `event.key` ([[wiki/concepts/event-listener-javascript]]).
- **Valor confirmado** (select, validar ao sair do campo): `change`.
- **Enviar o formulário:** `submit` no `form`, que pega também o Enter ([[wiki/concepts/formulario-html]]).

No callback em `function`, `this.value` é o valor do campo; em arrow function, use `event.currentTarget.value` ([[wiki/concepts/this-javascript]]).

## No JavaScript Ninja, semana 25, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: `input` ("com HTML5 [...] quando você começa a digitar") com `console.log(this.value)`; `keyup` mostra o valor só ao soltar; `keydown` "várias vezes" segurando a tecla; um `select` com opções 1, 2 e 3 escuta a mudança e copia `this.value` para o input com `document.querySelector('[data-js="input"]').value = this.value`.

Ver também [[wiki/concepts/atributos-data-html]].

## No JavaScript Ninja, semana 31, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]], o `submit` com o padrão cancelado pega o `value` do `textarea` e joga no `innerHTML`, a montagem da demo de [[wiki/concepts/xss|XSS]].

## Key sources

- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: input, keyup, keydown e change no select
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: submit com preventDefault e textarea.value
