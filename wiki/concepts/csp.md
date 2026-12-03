---
type: concept
title: "Csp"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-03
source_count: 4
tags: [csp]
skill: tech-mentor-security
status: stub
---

# Csp

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/browser-security]]: [[wiki/concepts/csp]]
- Em [[wiki/sources/go-core]]: [[wiki/concepts/csp]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Eventos inline

Uma política `script-src` sem `'unsafe-inline'` bloqueia atributos `on*` (`onclick="..."`) e URLs `javascript:` `[external]` (https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/script-src). É um motivo concreto para o "não use" de [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]] ([[wiki/concepts/eventos-inline-html]]).

## innerHTML e onerror (JavaScript Ninja, semana 31)

Em [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]], o `onerror` inline injetado pelo `innerHTML` executa; uma CSP sem `'unsafe-inline'` o bloquearia mesmo se o HTML passasse (precisão da wiki, a aula não fala de CSP).

## Key sources

- [[wiki/sources/browser-security]]
- [[wiki/sources/go-core]]
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: eventos inline e javascript: (precisão: bloqueados pela CSP)
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: onerror injetado; CSP como camada (precisão)
