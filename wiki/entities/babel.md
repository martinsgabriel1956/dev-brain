---
type: entity
title: "Babel"
aliases: ["Babel.js", "babeljs", "@babel/core"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 5
tags: [ferramenta, transpilador, javascript, jsx, build, frontend]
skill: tech-mentor-frontend
status: stub
---

# Babel

Compilador de JavaScript: lê código com sintaxe nova (ES2015+, JSX, TypeScript com preset) e gera JavaScript que os navegadores-alvo entendem ([[wiki/concepts/transpilador]]). É ele que transforma o [[wiki/concepts/jsx|JSX]] em chamadas `React.createElement` (ou `jsx()` no runtime novo).

Foi o padrão do ecossistema [[wiki/entities/react|React]] de 2015 até o começo dos anos 2020, dentro do Webpack e do [[wiki/entities/create-react-app|create-react-app]]. Hoje a maior parte das ferramentas usa compiladores em Rust ou Go (SWC, esbuild, Oxc, via Vite e Turbopack); o Babel segue em uso por plugins específicos, como o do React Compiler ([[wiki/concepts/react-compiler]]). `[skill: tech-mentor-frontend]`

## No React: The Complete Guide

Em [[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]], [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] escolhe Babel como pré-processador de JavaScript no [[wiki/entities/codepen|CodePen]]: "compila o código JavaScript de próxima geração [...] para um código que roda bem no navegador, para que a gente escreva código com todos os recursos que queremos, mas entregue código que funciona no navegador". Sem ele o JSX "normalmente não funcionaria". No CodePen a compilação acontece no navegador; em projeto, no build.

## Key sources

- [[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]
- [[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]]: Babel e Webpack no FrontPUSH (citado antes desta página existir)

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

No módulo 02, o Babel aparece como opção "ES6 / Babel" do [[wiki/entities/jsbin|JSBin]] para rodar campos de classe, então uma proposta ([[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]), e como o compilador implícito do setup prometido no encerramento ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]
- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

Compilador com presets plugado no [[wiki/entities/webpack]] ([[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]); é ele que gera o `React.createElement` mostrado à mão na aula 06 ([[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]
- [[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]
