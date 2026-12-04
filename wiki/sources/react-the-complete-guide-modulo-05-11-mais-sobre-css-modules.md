---
type: source
title: "Mais sobre CSS Modules (React: The Complete Guide, módulo 05, aula 11)"
aliases: ["Max React módulo 05 aula 11", "styling-11-more-on-css-modules", ".module.css"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, css-modules, create-react-app, media-query, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Mais sobre CSS Modules (React: The Complete Guide, módulo 05, aula 11)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) aplica [[wiki/concepts/css-modules|CSS Modules]] ao `Person.js`: volta à div normal, `import classes from './Person.css'` e `className={classes.Person}`. A media query fica no próprio `Person.css`, porque com CSS Modules se escreve **CSS normal**; só a forma de importar muda. O curso segue com CSS Modules daqui em diante, pela separação entre JS e CSS. Em **react-scripts 2.x ou superior**, basta nomear o arquivo `*.module.css` e importar dele, sem ejetar.

## Key Claims

- "Você escreve código CSS normal, você tem arquivos CSS normais; só a forma como você os adiciona é especial."
- A classe `Person` "não se aplica a toda classe Person no app inteiro, mas só a classes Person usadas nos arquivos onde importamos".
- "Ao longo deste curso, porém, vou usar CSS Modules."
- Radium e styled-components continuam opções válidas.

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]
- [[wiki/entities/create-react-app]], [[wiki/entities/radium]], [[wiki/entities/styled-components]]

## Concepts

- [[wiki/concepts/css-modules]], [[wiki/concepts/design-responsivo]] (media query), [[wiki/concepts/css-in-js]]

## Precisões e tensões com a wiki

- **A convenção `.module.css` venceu:** é a do CRA 2+, do Vite e do Next.js, e a skill aponta CSS Modules como padrão no App Router (sem runtime, compatível com RSC) `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`). Confiança alta.
- **TypeScript:** `typescript-plugin-css-modules` dá autocompletar e checagem de `classes.X` `[skill: tech-mentor-frontend]`.

## Continuação

- Fim do módulo 05. Próximo: [[wiki/sources/react-the-complete-guide-modulo-06-01-introducao]] (módulo 06, Debugging).
