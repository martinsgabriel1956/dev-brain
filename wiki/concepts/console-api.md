---
type: concept
title: "API de console"
aliases: ["console", "console.log", "console.time", "console.timeEnd", "console.table", "console.clear", "Console Standard"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 2
tags: [javascript, debugging, console, devtools, browser-api]
skill: lang-dynamic
status: stub
---

# API de console

O objeto global `console`, com métodos para escrever no console do ambiente. Não é do ECMAScript: é especificado pelo Console Standard do WHATWG e implementado por navegadores, Node, Deno e Bun `[external]`. É debug sem pausa: mostra valores enquanto o programa segue, ao contrário do [[wiki/concepts/breakpoint-de-depuracao]].

## Métodos

| Método | O que faz |
|---|---|
| `console.log(...)` | Escreve valores; no navegador, cada linha mostra `arquivo:linha` com link para o código |
| `console.clear()` | Limpa o console (no Chrome mostra "Console was cleared") |
| `console.time(label)` / `console.timeEnd(label)` | Mede o tempo entre as duas chamadas com o mesmo rótulo; `timeLog(label)` dá parciais `[external]` |
| `console.table(dados, colunas?)` | Mostra array de objetos como tabela; colunas são a união das chaves |
| `console.group` / `groupCollapsed` / `groupEnd` | Agrupa mensagens `[external]` |
| `console.assert(cond, ...)` | Escreve só se a condição for falsa `[external]` |
| `console.count(label)` | Conta quantas vezes passou ali `[external]` |
| `console.warn` / `console.error` | Mensagens com nível e, no navegador, stack trace `[external]` |

## No JavaScript Ninja, semana 23 ([[wiki/entities/fernando-daciuk|Fernando Daciuk]])

- "O console [...] é uma parte do browser [...] não é do JavaScript"; inspecionar `console` no próprio console lista os métodos; `console.clear()` ([[wiki/sources/javascript-ninja-debug-parte-3]]).
- `console.time`/`timeEnd` em volta de um `for` de 10 mil `console.log` mediu quase 3 s; `console.table` numa lista de compras ([[wiki/sources/javascript-ninja-debug-parte-4]]).
- **Precisão:** o tempo medido era quase todo do `console.log` no DevTools. Um `for` vazio de 10 mil voltas leva cerca de 0,15 ms no Node 22 (verificado). Logar dentro de um trecho medido distorce a medida.

## Em outros cursos

- [[wiki/entities/mayk-brito|Mayk Brito]] (NLW): "Console log tira todas as dúvidas da gente"; [[wiki/entities/nasser|Násser]] (FrontPUSH): logar em cada bifurcação ([[wiki/concepts/debugging]]).

## Relacionados

- [[wiki/concepts/debugging]]
- [[wiki/entities/chrome-devtools]]
- [[wiki/concepts/event-loop-performance-js]]: para medir trabalho que trava a thread, o painel Performance mostra mais que `console.time`.

## Key sources

- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: console como objeto do browser; console.clear
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: console.time, console.timeEnd e console.table
