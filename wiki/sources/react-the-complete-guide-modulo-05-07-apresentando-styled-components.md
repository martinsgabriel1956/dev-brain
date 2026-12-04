---
type: source
title: "Apresentando o styled-components (React: The Complete Guide, módulo 05, aula 07)"
aliases: ["Max React módulo 05 aula 07", "styling-07-introducing-styled-components", "styled.div"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, styled-components, css-in-js, tagged-template, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-07-apresentando-styled-components.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Apresentando o styled-components (React: The Complete Guide, módulo 05, aula 07)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) remove o Radium e instala o [[wiki/entities/styled-components]] (`npm install --save styled-components`, v4 no anexo):

1. **Tagged template:** `` styled.button`...` `` é uma chamada de função (método do objeto `styled`) com o texto entre crases como argumento. É JavaScript puro, não React ([[wiki/concepts/template-literals]]).
2. `styled` tem um método por elemento HTML (`div`, `button`, `a`, `p`, `h1`...).
3. Em `Person.js`: `const StyledDiv = styled.div` com o CSS do `Person.css` **sem o seletor** `.Person`, inclusive a `@media` (também sem seletor). O `import './Person.css'` sai.
4. Cada método **retorna um componente React**: `StyledDiv` não é função escrita à mão, é o resultado da chamada; por isso o nome começa com maiúscula e vira `<StyledDiv>...</StyledDiv>`.

## Key Claims

- "Isto é JavaScript normal, porém; é um recurso chamado tagged templates."
- "Todo método fornecido por este objeto styled [...] retorna um componente React."
- "Garanta que está usando uma versão recente do React para isto; no meu caso, estou usando React 16.10."
- "Uma boa mistura de CSS e JavaScript, tudo num arquivo."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]
- [[wiki/entities/styled-components]], [[wiki/entities/radium]]

## Concepts

- [[wiki/concepts/css-in-js]], [[wiki/concepts/template-literals]], [[wiki/concepts/design-responsivo]] (media query), [[wiki/concepts/componentizacao]]

## Precisões e tensões com a wiki

- **styled-components está em modo de manutenção** desde 2025, anunciado pelo mantenedor; recomenda não adotar em projeto novo `[external]` https://opencollective.com/styled-components/updates/thank-you. Confiança média.
- **Runtime:** o CSS é gerado no navegador durante o render, o que custa e não funciona em React Server Components; a skill indica CSS Modules, Tailwind ou zero-runtime (Vanilla Extract, Panda, StyleX) `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`).
- **"Não sabemos" se é classe ou função:** na v4 é um componente com `forwardRef`; na prática, irrelevante.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]]
