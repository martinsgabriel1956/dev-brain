---
type: entity
title: "Webpack"
aliases: ["webpack", "Webpack 4", "Webpack 5"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 5
tags: [ferramenta, bundler, build, javascript, css, frontend]
skill: tech-mentor-frontend
status: stub
---

# Webpack

[[wiki/concepts/bundler|Bundler]] de JavaScript (2012): parte de um arquivo de entrada, segue os `import` e gera poucos arquivos para o navegador. Por *loaders* e plugins, aplica outras etapas antes de empacotar: [[wiki/entities/babel|Babel]] para JS moderno e JSX, CSS importado em JS, imagens, minificação. Foi o build padrão do ecossistema [[wiki/entities/react|React]] de 2015 até o começo dos anos 2020, escondido dentro do [[wiki/entities/create-react-app]].

**Hoje:** o Vite (dev server sem bundle, servindo módulos ES nativos; build com Rollup, migrando para Rolldown) virou o padrão para SPA, e o Next.js usa Turbopack. O Webpack 5 segue em projetos existentes e no Module Federation `[skill: tech-mentor-frontend]` (`frontend-build.md`).

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

- Aula 02: "o padrão de fato para bundling hoje em dia" (2017); aplica etapas de build antes de empacotar, como o Babel com presets ([[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]).
- Aula 20: graças a ele dá para `import './Person.css'` num arquivo JS; ele injeta tags `<style>` no `<head>` e autoprefixa o CSS. No build de produção, o CSS é extraído para arquivo ([[wiki/sources/react-the-complete-guide-modulo-03-20-estilizando-com-folhas-de-estilo]]).
- Aula 22: cuida da folha `UserOutput.css` importada ([[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]).

Também citado na wiki em [[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]] e em [[wiki/concepts/bundler]].

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]
- [[wiki/sources/react-the-complete-guide-modulo-03-20-estilizando-com-folhas-de-estilo]]
- [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 10: após `npm run eject`, `webpack.config.dev.js` e `webpack.config.prod.js` ganham `modules: true` e `localIdentName: '[name]__[local]__[hash:base64:5]'` no `css-loader`, ligando [[wiki/concepts/css-modules]] ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]], o código que chega ao navegador é "otimizado e empacotado"; os [[wiki/concepts/source-map|source maps]] gerados no build permitem debugar o original.
