---
type: source
title: "Tratando eventos com métodos (React: The Complete Guide, módulo 03, aula 14)"
aliases: ["Max React módulo 03 aula 14", "base-syntax-14-handling-events", "onClick", "switchNameHandler"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, eventos, onclick, handler, this, arrow-function, componente-de-classe, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-14-tratando-eventos.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Tratando eventos com métodos (React: The Complete Guide, módulo 03, aula 14)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) liga o botão:

1. **`onClick` com C maiúsculo** no JSX; no HTML é `onclick` ([[wiki/concepts/eventos-inline-html]]).
2. **Convenção de nome:** `switchNameHandler`, sufixo *Handler* para indicar um método que não se chama diretamente, só se atribui ao evento.
3. **Campo-arrow:** `switchNameHandler = () => { console.log('Was clicked!') }`, uma propriedade que guarda uma função.
4. **Sem parênteses:** `onClick={this.switchNameHandler}`. Com `()`, rodaria no render. Passa-se a **referência**.
5. **Por que a arrow:** com outra sintaxe, `this` dentro do handler não seria a classe em tempo de execução, "por causa de como o `this` funciona no ES5".

O console mostra `Was clicked!`.

## Key Claims

- "Em JavaScript normal, e em HTML normal, para ser preciso, seria onclick com c minúsculo. Agora, no JSX [...] é onClick com C maiúsculo."
- "Você tipicamente usa handler aqui para indicar que este é um método que você não está chamando ativamente, mas que está atribuindo como event handler."
- "Não adicione parênteses [...] Isso o executaria imediatamente, assim que o React renderizasse isto no DOM."
- "Se você não usar a sintaxe this aqui, basicamente onde você atribui uma função a uma propriedade [...] this então não vai se referir à classe em tempo de execução."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/chrome-devtools]].

## Concepts

- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/classes-javascript]]
- [[wiki/concepts/funcoes-de-primeira-classe]]: passar a função como valor
- [[wiki/concepts/eventos-inline-html]], [[wiki/concepts/event-listener-javascript]]

## Precisões e tensões com a wiki

- **Por que o `this` se perde:** `onClick={this.handler}` entrega só a função; quando o React a chama, ela é uma função solta, e em classe (sempre em modo estrito) o `this` é `undefined`. O campo-arrow captura a instância na criação; a alternativa da época era `this.handler = this.handler.bind(this)` no constructor ([[wiki/concepts/this-javascript]]). Confiança alta.
- **O `onClick` do React não é o atributo `onclick`.** É uma prop que o React liga por delegação de eventos na raiz (no `document` até o 16, no container do `createRoot` desde o 17) e entrega um evento sintético `[external]`. Confiança alta.
- **Em componentes funcionais** o problema some: o handler é uma função local que fecha sobre o state, sem `this` (aula 16).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-15-manipulando-o-state]]
