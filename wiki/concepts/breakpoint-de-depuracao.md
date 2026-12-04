---
type: concept
title: "Breakpoint de depuração"
aliases: ["breakpoint (debugger)", "ponto de parada", "debugger statement", "palavra-chave debugger", "step into", "step over", "step out", "Paused in debugger", "Deactivate breakpoints"]
date_created: 2026-12-02
date_updated: 2026-12-04
source_count: 6
tags: [debugging, breakpoint, devtools, javascript, call-stack, escopo]
skill: lang-dynamic
status: stub
---

# Breakpoint de depuração

Linha marcada onde o depurador pausa a execução antes de rodá-la. Parado, dá para ler o Call Stack (quem chamou quem), o Scope (variáveis locais, de closure e globais) e avaliar expressões no console com o escopo daquele ponto. Não confundir com [[wiki/concepts/breakpoint]], a largura de tela do design responsivo.

## No JavaScript Ninja, semana 23 ([[wiki/entities/fernando-daciuk|Fernando Daciuk]])

- **Criar:** no [[wiki/entities/chrome-devtools|DevTools]], aba Sources, clicar no número da linha. "Breakpoint é um ponto de parada" ([[wiki/sources/javascript-ninja-debug-parte-1]]).
- **A linha ainda não rodou:** "sempre na linha que ele parar significa que ele executou a linha anterior". A linha da declaração da função e linhas em branco não pausam ([[wiki/sources/javascript-ninja-debug-parte-2]]).
- **Ordem:** a pausa segue a execução, não a ordem do arquivo. Com breakpoints nas linhas 5 (dentro de `sum`) e 9 (a chamada), para primeiro na 9.
- **Breakpoint dentro de callback** pausa a cada chamada: no `reduce`, mostra acumulado e item de cada volta (1 e 21, 22 e 32, 54 e 4) ([[wiki/concepts/metodos-de-array-javascript]]).
- **Console na pausa** enxerga as variáveis locais; fora dela, não ([[wiki/concepts/escopo-javascript]]).
- **Controles:** continuar (F8) vai ao próximo breakpoint; step over (F10) avança uma linha; step into entra na próxima chamada de função mesmo sem breakpoint nela; step out volta a quem chamou; "Deactivate breakpoints" ignora todos sem apagá-los ([[wiki/sources/javascript-ninja-debug-parte-3]]).
- **`debugger` no código** pausa como um breakpoint, só com o DevTools aberto. Remover antes de produção. A aula diz que a palavra "não faz parte do JavaScript"; faz: é a instrução *DebuggerStatement* do ECMAScript desde o ES5, no-op sem depurador conectado (verificado no Node 22) `[external]` ([MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/debugger)).
- "O que você vai precisar mesmo é dos breakpoints" ([[wiki/sources/javascript-ninja-debug-parte-4]]).

## Além da aula `[external]`

- **Breakpoint condicional** (pausa só quando uma expressão é verdadeira) e **logpoint** (loga sem pausar e sem editar o código), pelo botão direito no número da linha no Chrome.
- **Breakpoints de evento e de DOM:** pausar em qualquer `click`, ou quando um nó é alterado.
- **Pause on exceptions:** pausar onde um erro é lançado.
- No Node, `node --inspect` (ou `--inspect-brk`) liga o mesmo depurador do Chrome; no VS Code, via `launch.json` ([[wiki/concepts/setup-live-reload-debug-testes]]).

## Relacionados

- [[wiki/concepts/debugging]]
- [[wiki/concepts/console-api]]: a outra forma de debug da semana, que não pausa.

## Key sources

- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: criar breakpoint, Call Stack, Scope, step over
- [[wiki/sources/javascript-ninja-debug-parte-2]]: JavaScript Ninja, semana 23, vídeo 02: continuar, ordem de parada, reduce passo a passo, console no escopo
- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: desativar, step into/out, a palavra debugger
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: breakpoints como a ferramenta principal

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]: breakpoint no `nameChangedHandler`, digitar uma letra para pausar (o input já mostra a letra, porque o React ainda não sobrescreveu o valor), *step into* no `findIndex` e hover nas variáveis para ver `p.id` definido e `p.userId` `undefined`. O fluxo é o mesmo da semana 23 do JavaScript Ninja, aplicado a código React via [[wiki/concepts/source-map]]. A aula 04 lembra que o [[wiki/entities/react-developer-tools]] leva direto ao código do componente para pôr breakpoints ([[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]).

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]
- [[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]
