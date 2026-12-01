---
type: concept
title: "alert, confirm e prompt (diálogos nativos do navegador)"
aliases: ["alert", "window.alert", "prompt", "window.prompt", "confirm", "window.confirm", "diálogos nativos", "caixa de alerta"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 3
tags: [javascript, navegador, window, alert, prompt, confirm, dialogo, ux, frontend]
skill: lang-dynamic
status: stub
---

# alert, confirm e prompt (diálogos nativos do navegador)

Três métodos de [[wiki/concepts/window-e-bom|window]] que abrem uma caixa do próprio navegador e esperam o usuário. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Window/alert

| Método | Mostra | Devolve |
|---|---|---|
| `alert(msg)` | mensagem e OK | `undefined` |
| `confirm(msg)` | mensagem, OK e Cancelar | `true` / `false` |
| `prompt(msg, padrao)` | mensagem, campo de texto, OK e Cancelar | o texto (string, vazia se nada digitado) ou `null` no Cancelar |

- **Bloqueiam:** são modais e síncronos. O JavaScript da página para na linha até a resposta, e a aba não aceita cliques. Outras abas seguem normais.
- **Não se estilizam:** a caixa é do navegador, com texto puro.
- **Restrições:** o Chrome bloqueia os três vindos de iframe de outra origem (desde a versão 92), e o usuário pode silenciar uma página que abre diálogos em sequência.
- **`prompt` no `if`:** `null` e `""` são os dois falsy ([[wiki/concepts/truthy-e-falsy]]), então `if (resposta)` não distingue "cancelou" de "deu OK vazio". Para isso, `resposta === null`.
- **Fora do navegador:** o Node não tem nenhum dos três (`typeof alert` é `'undefined'` no Node 22); o Deno os implementa no terminal.
- **Substituto:** `<dialog>` com `showModal()` dá caixa estilizável, acessível e sem bloquear a thread; a resposta chega por evento ou Promise ([[wiki/concepts/modal]]). Para depuração, `console.log` no lugar de `alert`.

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] mostra o `alert` ("essa caixinha de alerta com a mensagem que eu passei, um botãozinho de OK") e o `prompt` (pergunta, resposta, OK ou Cancelar, com o retorno num `if`). Sobre o `alert`: bloqueia "toda navegação", e bibliotecas fazem a caixa "com CSS"; "interessante conhecer [...] mas não necessariamente vai utilizar". `confirm` não aparece. `[external]` O teste `if (resposta)` da demo trata OK vazio como Cancelar.

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], o `prompt` vai numa variável `name` e o `if` testa se é "um valor truthy": "Olá, Fernando" ou "não respondeu". Entra o `confirm`, para confirmar "uma deleção": sem caixa de entrada, "vai retornar boolean". Resumo da aula: o `alert` mostra mensagem com OK, o `confirm` pede sim ou não, o `prompt` pede "uma entrada de dados"; a caixa muda por navegador (Chrome × Firefox).

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], um `addEventListener('click', ...)` no `document` mostra um `alert` em qualquer clique da página, como demonstração de que "eu posso colocar eventos em qualquer lugar".

## Key sources

- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: alert bloqueia a navegação; prompt no if
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: prompt no if com truthy; confirm devolve boolean
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: alert em qualquer clique do document
