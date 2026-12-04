---
type: source
title: "Entendendo a propriedade children (React: The Complete Guide, módulo 03, aula 12)"
aliases: ["Max React módulo 03 aula 12", "base-syntax-12-understanding-the-children-property", "props.children"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, props, children, composicao, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo a propriedade children (React: The Complete Guide, módulo 03, aula 12)

## TL;DR

Aula de 2:30 de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Para exibir o que vem entre as tags do componente (`My Hobbies: Racing`, no Manu), o `Person` passa a retornar uma `div` com dois parágrafos, e o segundo é `<p>{props.children}</p>`. `children` é uma prop **reservada** que o React preenche: texto, HTML complexo, listas ou outros componentes. Max e Stephanie, sem conteúdo entre as tags, renderizam um `<p>` vazio, porque `props.children` é "undefined, ou null". Atributos servem a dados; `children`, a conteúdo estruturado.

## Key Claims

- "Existe uma prop especial que podemos acessar; o React nos dá acesso a ela."
- "children se refere a quaisquer elementos, e isso inclui texto puro [...] e você poderia aninhar código HTML complexo no meio também."
- "O parágrafo está ali, só está vazio, porque props.children é basicamente undefined, ou null."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/chrome-devtools]].

## Concepts

- [[wiki/concepts/children-react]] (criado neste ingest)
- [[wiki/concepts/props-react]]
- [[wiki/concepts/heranca-vs-composicao]]: `children` é o mecanismo de composição do React
- [[wiki/concepts/renderizacao-condicional]]: o `<p>` vazio se evita com `{props.children && <p>...</p>}`

## Precisões e tensões com a wiki

- **É `undefined`, não `null`.** Sem conteúdo entre as tags, a prop `children` simplesmente não existe no objeto. `undefined`, `null` e booleanos não renderizam nada, por isso o `<p>` fica vazio ([[wiki/concepts/children-react]]). Confiança alta.
- **"Reservada" em termos.** `children` é uma prop comum que o JSX preenche; dá para passá-la explicitamente (`<Person children="x" />`), e o conteúdo entre as tags tem precedência. Confiança alta.
- **Concorda com a wiki:** a NLW #2 (dia 1) usa `props.children` no `PageHeader` ([[wiki/concepts/props-react]]).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state]]
