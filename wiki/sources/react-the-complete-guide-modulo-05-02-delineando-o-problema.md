---
type: source
title: "Delineando o conjunto de problemas (React: The Complete Guide, módulo 05, aula 02)"
aliases: ["Max React módulo 05 aula 02", "styling-02-outlining-the-problem-set"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, estilo-inline, hover, escopo, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-02-delineando-o-problema.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Delineando o conjunto de problemas (React: The Complete Guide, módulo 05, aula 02)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) mostra os dois problemas do módulo no botão `Toggle Persons`:

1. **Sem hover:** o botão usa um objeto `style` inline, e inline não aceita pseudosseletores. Mover para o CSS resolve o `:hover`, mas afeta **todos** os botões do app, até de outros componentes.
2. **Estilo dinâmico:** o botão deve ficar verde quando o clique vai mostrar as pessoas e vermelho quando vai escondê-las.

## Key Claims

- "O problema é que não podemos usar pseudosseletores aqui. A vantagem, claro, é que a estilização só é aplicada a este botão."
- O CSS no arquivo "afetaria globalmente todos os botões da nossa aplicação, mesmo que estivessem colocados em outros componentes".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]

## Concepts

- [[wiki/concepts/estilo-inline-react]], [[wiki/concepts/pseudo-classe-css]], [[wiki/concepts/poluicao-do-escopo-global]], [[wiki/concepts/css]]

## Precisões e tensões com a wiki

- **O global só vale para seletores genéricos.** Uma classe com nome próprio (`.toggle-btn`) já limita o alcance; o risco é colisão de nomes em app grande, que é o que CSS Modules resolve (aula 10). Ver [[wiki/concepts/especificidade-css]].
- **Hoje:** CSS Modules, Tailwind ou CSS-in-JS de zero runtime dão escopo com CSS completo `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-03-definindo-estilos-dinamicamente]]
