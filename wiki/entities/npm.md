---
type: entity
title: "npm"
aliases: ["Node Package Manager", "npm install", "npm start", "npm run"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 6
tags: [ferramenta, gerenciador-de-pacotes, nodejs, javascript, dependencias]
skill: tech-mentor-frontend
status: stub
---

# npm

Gerenciador de pacotes que vem com o [[wiki/entities/nodejs|Node.js]] e o registro público de pacotes JavaScript. Lê o `package.json` (dependências e scripts), instala tudo em `node_modules` e trava as versões no `package-lock.json`. `npm start` e `npm test` rodam os scripts de mesmo nome; os demais, com `npm run <nome>`. Alternativas: yarn, pnpm, Bun.

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

- Aula 02: "o padrão de fato para gerenciar dependências também em projetos de front end"; React, ReactDOM e as ferramentas de build são dependências ([[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]).
- Aula 03: o Node é instalado só para ter o npm e o servidor de desenvolvimento; `npm install create-react-app -g` e `npm start` ([[wiki/sources/react-the-complete-guide-modulo-03-03-usando-create-react-app]]). O padrão logo virou `npx`, que roda o pacote sem instalar globalmente `[external]`.
- Aula 04: `package.json` com três dependências, lock files "ignoráveis", `node_modules` gerado pelo `npm install`; `start` é exceção que dispensa `run` ([[wiki/sources/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]
- [[wiki/sources/react-the-complete-guide-modulo-03-03-usando-create-react-app]]
- [[wiki/sources/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas]]

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- `npm install --save radium` e `npm install --save styled-components` ([[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]], [[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]); `npm run eject` ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).
