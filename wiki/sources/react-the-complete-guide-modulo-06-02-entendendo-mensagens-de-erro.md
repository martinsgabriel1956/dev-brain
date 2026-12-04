---
type: source
title: "Entendendo as mensagens de erro do React (React: The Complete Guide, módulo 06, aula 02)"
aliases: ["Max React módulo 06 aula 02", "debugging-02-understanding-error-messages", "cannot read property value of undefined"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, debugging, mensagem-de-erro, undefined, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo as mensagens de erro do React (React: The Complete Guide, módulo 06, aula 02)

## TL;DR

Max planta um erro no `nameChangedHandler`: `event.input.value` no lugar de `event.target.value`. O app abre e alterna pessoas normalmente; o erro só aparece ao digitar. A mensagem *cannot read property value of undefined* aponta `nameChangedHandler`, `App.js`, linha 27, e o overlay de desenvolvimento destaca a expressão. Leitura: "a parte antes de `value`" é `undefined`, porque `event` não tem `input`. Qual é a propriedade certa (`target`) fica por conta da documentação do evento de input. Regra da aula: não entrar em pânico, ler a mensagem do topo e ir ao número da linha.

## Key Claims

- "Sempre role até o topo para ver sua mensagem de erro."
- *Cannot read property X of undefined* significa que o que vem antes de `.X` é `undefined` ([[wiki/concepts/null-e-undefined]]).
- A mensagem diz o quê e onde, não a correção.
- Mesmo com mensagem enigmática, o número da linha costuma levar ao problema.

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/create-react-app]] (o overlay)

## Concepts

- [[wiki/concepts/debugging]], [[wiki/concepts/null-e-undefined]], [[wiki/concepts/two-way-binding]] (o `onChange` do input)

## Precisões e tensões com a wiki

- **Texto atual da mensagem:** o V8 trocou o formato em 2021; hoje o Chrome mostra *Cannot read properties of undefined (reading 'value')* `[external]`. Confiança alta.
- **O overlay "no meio" não é do React:** é o `react-error-overlay` do CRA (via `react-dev-utils`, que o anexo traz), equivalente ao overlay do Vite. Não existe em produção `[external]`. Confiança alta.
- **Erro em event handler não chega a um error boundary:** este erro acontece dentro do `onChange`, fora do render, e o [[wiki/concepts/error-boundary]] da aula 05 não o pegaria `[skill: tech-mentor-frontend]` (`frameworks/react-core.md`, limitações).
- **TypeScript evita a classe toda:** `event.input` num `React.ChangeEvent<HTMLInputElement>` é erro de compilação `[skill: tech-mentor-frontend]` (`frontend-typescript.md`). Literal: "isso deve permitir que você corrija o valor" (provavelmente "o erro").

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]
