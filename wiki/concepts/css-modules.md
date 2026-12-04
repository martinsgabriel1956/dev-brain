---
type: concept
title: "CSS Modules"
aliases: ["CSS Module", "módulos CSS", ".module.css", "css modules"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [frontend, css, css-modules, escopo, react, build]
skill: tech-mentor-frontend
status: stub
---

# CSS Modules

Arquivo CSS comum cujos **nomes de classe ganham escopo local** no build: ao importar `import classes from './App.css'` (ou `styles from './App.module.css'`), o bundler troca cada classe por um nome único (ex.: `App__Button__x7f2a`) e devolve um objeto `{ Button: 'App__Button__x7f2a', ... }`. O JSX usa `className={classes.Button}`. Resolve a [[wiki/concepts/poluicao-do-escopo-global|colisão de nomes]] do CSS global sem sair do CSS: media queries, pseudo-classes e `@keyframes` funcionam normalmente.

- **Sem runtime:** tudo acontece no build, por isso funciona com SSR e React Server Components; a skill o indica como padrão no Next.js App Router, ao lado do Tailwind `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`).
- **Convenção `*.module.css`:** CRA 2+, Vite e Next.js reconhecem o sufixo sem configuração. Antes disso, era preciso ligar `modules: true` no `css-loader` do [[wiki/entities/webpack]].
- **Limites:** o escopo é por **arquivo**; seletores de tag (`.App button`) seguem alcançando descendentes; classes dinâmicas exigem montar a string (`join`, `clsx`) ([[wiki/concepts/classname-dinamico-react]]).
- **Alternativas:** [[wiki/concepts/css-in-js]] (styled-components, Vanilla Extract), Tailwind, BEM por convenção.

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 10: `npm run eject` no react-scripts 1, `modules: true` e `localIdentName: '[name]__[local]__[hash:base64:5]'` no dev e no prod; `classes.App`, `classes.red`, `classes.Red`; variante com `.App button` ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).
- Aula 11: `classes.Person` com a media query no próprio CSS; a partir do react-scripts 2, `*.module.css` sem eject; o curso adota CSS Modules daqui em diante ([[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]).
- Aula 04: as classes globais `red`/`bold` que a aula 10 converte ([[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]]
- [[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]
- [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]
