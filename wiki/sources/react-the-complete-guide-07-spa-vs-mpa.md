---
type: source
title: "Single page applications e multi-page applications (React: The Complete Guide, módulo 01, aula 07)"
aliases: ["Max React aula 07", "getting-started-08-course-outline (arquivo trocado)", "SPA vs MPA (Maximilian)"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, spa, mpa, multi-page-application, reactdom-render, widgets, islands, react-router, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-07-spa-vs-mpa.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Single page applications e multi-page applications (React: The Complete Guide, módulo 01, aula 07)

## TL;DR

Aula de cerca de 3,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Com React, Angular ou Vue dá para fazer dois tipos de aplicação.

- **[[wiki/concepts/single-page-application|SPA]]:** o servidor devolve um único HTML, na primeira visita; depois "tudo é gerenciado com JavaScript". A página inteira é de componentes, sob um componente raiz "exclusivamente sob o controle do React". **Um** `ReactDOM.render`.
- **[[wiki/concepts/multi-page-application|MPA]]:** uma página HTML por rota (`example.com` e `example.com/users` são duas páginas). O React aparece só em "pequenos widgets", como uma galeria de imagens, no meio de HTML e CSS comuns. Os widgets "não sabem da existência uns dos outros". **Vários** `ReactDOM.render`, um por lugar da página.
- **Por que SPA é mais popular:** nunca volta ao servidor para recarregar; mesmo esperando, mostra-se um spinner num app que continua reativo, em vez de uma tela de carregamento.
- O código React "não vai mudar" entre os dois. O curso cobre ambos, foca em SPA, que permite usar o [[wiki/entities/react-router|React Router]].

## Key Claims

- "Numa single page application, recebemos de volta do servidor só um único arquivo HTML."
- "Numa multi-page application, recebemos de volta várias páginas HTML, em que cada página tem o conteúdo de uma dada rota."
- "Em multi-page applications, também podemos usar o React, mas só para criar pequenos widgets."
- "Os widgets individuais não sabem da existência uns dos outros."
- "Só precisamos de uma chamada ao ReactDOM.render porque só temos um componente App raiz, que é montado no DOM e que hospeda todos os outros componentes React."
- "A abordagem mais popular hoje em dia é usar a abordagem de single page application, porque [...] nunca precisa voltar ao servidor e recarregar a página."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]], [[wiki/entities/react-router]], [[wiki/entities/vue]].

## Concepts

- [[wiki/concepts/single-page-application]]
- [[wiki/concepts/multi-page-application]] (criado neste ingest)
- [[wiki/concepts/client-side-routing]]
- [[wiki/concepts/renderizacao-ssr-vs-csr]]
- [[wiki/concepts/ajax]]

## Precisões e tensões com a wiki

- **O pêndulo voltou.** Em 2017 SPA era a escolha padrão; em 2026 o padrão é híbrido: o servidor manda HTML pronto por rota (bom para primeira carga e SEO) e o cliente assume depois, com navegação sem recarregar (Next.js, React Router 7, Remix). A documentação do React desaconselha começar com SPA pura. ([[wiki/concepts/renderizacao-ssr-vs-csr]], [[wiki/entities/nextjs]]) `[skill: tech-mentor-frontend]` Confiança alta.
- **O "widget em MPA" ganhou nome: islands architecture.** Página estática com ilhas interativas hidratadas à parte (Astro, Fresh). A skill registra o mesmo trade-off que ele aponta: menos JS, mas comunicação difícil entre ilhas ("não sabem uns dos outros"). `[skill: tech-mentor-frontend]` ([[wiki/concepts/multi-page-application]]).
- **"Nunca volta ao servidor" vale para o HTML, não para os dados.** A SPA continua buscando dados (o próprio curso tem módulo de HTTP); o que some é o recarregamento da página ([[wiki/concepts/ajax]]). Também se paga um bundle maior na primeira visita.
- **`ReactDOM.render` hoje é `createRoot`,** e a ideia de um root por widget continua igual: um `createRoot` por ponto de montagem ([[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]).
- **Concorda com a wiki** em [[wiki/concepts/client-side-routing]]: o roteamento no cliente é o que a SPA exige e o motivo do React Router.

## Open Questions

- **Arquivo trocado:** veio em `getting-started-08-course-outline.vtt`; o conteúdo é o de SPA × MPA.
- "Componentes teóricos": ele quer dizer que dá para pensar a MPA em componentes, mas só os widgets são componentes React de fato.

## Raw quotes

- "A página inteira não está sob o controle do React."

## Continuação

- [[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]
