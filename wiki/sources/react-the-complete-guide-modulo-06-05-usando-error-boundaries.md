---
type: source
title: "Usando error boundaries (React: The Complete Guide, módulo 06, aula 05)"
aliases: ["Max React módulo 06 aula 05", "debugging-05-using-error-boundaries", "componentDidCatch"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, error-boundary, componente-de-classe, error-handling, key, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-06-05-usando-error-boundaries.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Usando error boundaries (React: The Complete Guide, módulo 06, aula 05)

## TL;DR

Para código que pode falhar em runtime sem que dê para garantir o contrário (uma chamada a servidor, por exemplo), Max cria um [[wiki/concepts/error-boundary]], recurso do React 16. Simula a falha com `Math.random() > 0.7` → `throw new Error('Something went wrong')` no corpo de `Person` (30% por pessoa; com três, falha com frequência). `ErrorBoundary` é um [[wiki/concepts/componente-de-classe-react|componente de classe]] com state `{ hasError: false, errorMessage: '' }`; `componentDidCatch(error, info)` faz `setState({ hasError: true, errorMessage: error })`, e o `render` devolve a mensagem ou `this.props.children` ([[wiki/concepts/children-react]]). Em `App.js`, cada `Person` do `map` fica dentro de `<ErrorBoundary key={person.id}>`, e a `key` sobe para o elemento externo. Em desenvolvimento o overlay ainda cobre a tela; em produção aparece o fallback e o resto do app segue funcionando. Aviso: não espalhar boundaries, só onde a falha foge do seu controle; o curso remove tudo no módulo seguinte.

## Key Claims

- Precisa ser classe por causa do state e de `componentDidCatch` (na época, sem hooks).
- `componentDidCatch` dispara quando um componente envolvido lança erro.
- Em classe, props são `this.props`, como `this.state`.
- A `key` vai no elemento externo do `map`, "porque esse é o elemento que de fato replicamos" ([[wiki/concepts/reconciliacao]]).
- O overlay é só do modo de desenvolvimento; em produção, só o componente problemático é trocado pela mensagem.
- Erro em código normal é bug do desenvolvedor; boundary é para o que não se controla.

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]], [[wiki/entities/create-react-app]]

## Concepts

- [[wiki/concepts/error-boundary]], [[wiki/concepts/componente-de-classe-react]], [[wiki/concepts/children-react]], [[wiki/concepts/higher-order-component]], [[wiki/concepts/reconciliacao]], [[wiki/concepts/setstate]], [[wiki/concepts/try-catch-javascript]]

## Precisões e tensões com a wiki

- **Bug no código da aula (conferido no anexo `debugging--01-finished`):** `errorMessage: error` guarda o objeto `Error`, e `<h1>{this.state.errorMessage}</h1>` tenta renderizá-lo. Objeto não é filho válido no React ("Objects are not valid as a React child"), então o próprio boundary lançaria no render, e erro no próprio boundary sobe para o pai. O certo é `error.message` `[external]` + `[skill: tech-mentor-frontend]` (`frameworks/react-core.md`: boundary não captura erros nele mesmo). Confiança alta quanto ao comportamento; a aula não mostra o fallback em produção.
- **`getDerivedStateFromError`:** desde o React 16.6, o fallback vem do método estático `getDerivedStateFromError`, e `componentDidCatch` fica para logar (Sentry etc.) `[skill: tech-mentor-frontend]` (`frameworks/react-core.md`, `frontend-devtools.md`). Ainda não existe boundary como componente de função; na prática usa-se `react-error-boundary` `[external]` ([react.dev](https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary)).
- **Não é HOC:** Max chama `ErrorBoundary` de *higher-order component*, mas HOC é função que recebe e devolve componente (`Radium(App)`, módulo 05). Aqui é composição por [[wiki/concepts/children-react|children]]. Ver [[wiki/concepts/higher-order-component]].
- **O que fica de fora:** erros em event handlers (o erro da aula 02), código assíncrono e SSR `[skill: tech-mentor-frontend]`. "Reaches out to some web server" só cai no boundary se o erro for relançado durante o render.
- **"Person class":** `Person` é componente de função no anexo; literal da fala.
- **Concorda com a wiki:** o uso parcimonioso bate com [[wiki/concepts/try-catch-javascript]] e [[wiki/concepts/mascaramento-de-excecoes]]: capturar só onde há o que fazer com o erro.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]
