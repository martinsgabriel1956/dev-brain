---
type: entity
title: "Create React App"
aliases: ["CRA", "create-react-app", "react-scripts"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 13
tags: [react, build, scaffolding, ferramenta, descontinuado]
skill: tech-mentor-frontend
status: stub
---

# Create React App

Gerador oficial de projetos React (2016–2025), `npx create-react-app web --template typescript`. Escondia webpack, Babel, ESLint e Jest atrás do `react-scripts`.

Na NLW #1 com [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native|dia 1]] e [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]): gera o projeto web; no dia 3, a limpeza tira favicon, manifest, `serviceWorker`, `setupTests` e logos. A estrutura tem `public/index.html` só com a `div#root` e `src/index.tsx` com o `ReactDOM.render` ([[wiki/concepts/renderizacao-ssr-vs-csr|CSR]]).

**Descontinuado** em fevereiro de 2025. O time do React recomenda um framework (Next.js, React Router) ou um build tool (Vite, Parcel, Rsbuild) `[external]` (https://react.dev/blog/2025/02/14/sunsetting-create-react-app).

Relacionado: [[wiki/entities/react]], [[wiki/entities/typescript]].

## Na NLW #2, dia 1 (Diego Fernandes)

`yarn create react-app web --template typescript`; limpeza de README, CSS, teste, logo, `serviceWorker` (PWA) e `setupTests`; o `react-scripts` com Webpack e Babel. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]].

Em [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]], a aula diz que "por isso que tem o create-react-app, ele renderiza dentro dessa div chamada app". O CRA usa `div#root`, e o nome não vem da div; `#app` é o do Vue CLI.

## Key sources

- [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]: criação do projeto com template TypeScript
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: limpeza e estrutura
- [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]]: NLW #2, Diego, dia 1: template TypeScript e react-scripts
- [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]]: FrontPUSH, JavaScript aula 09: "create-react-app" atribuído à div#app (impreciso)
- [[wiki/sources/frontpush-spa-componentes-estrutura-app-js-componentizacao]]: FrontPUSH, React aula 05: a convenção App.js anunciada para as próximas aulas
- [[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]]: FrontPUSH, React aula 06: adotado para não configurar Babel e Webpack à mão ("uma função que o próprio Facebook disponibiliza"); descontinuado em 2025

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

A ferramenta "oficialmente recomendada" de 2017 ([[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]): `npm install create-react-app -g` e `create-react-app react-complete-guide --scripts-version 1.1.5`, `npm start` em `localhost:3000` ([[wiki/sources/react-the-complete-guide-modulo-03-03-usando-create-react-app]]); estrutura com `react-scripts`, `public/index.html` com `div#root`, `manifest.json` (PWA básico), `registerServiceWorker.js` e CSS global ([[wiki/sources/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]
- [[wiki/sources/react-the-complete-guide-modulo-03-03-usando-create-react-app]]
- [[wiki/sources/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas]]

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 10: `npm run eject` no react-scripts 1 (pede commit no Git) expõe `config/` e `scripts/` para ligar CSS Modules; Max mantém a versão 1 por gerar componente de classe ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).
- Aula 11: a partir do react-scripts 2, `*.module.css` funciona sem eject ([[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]).

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

- Aula 02: o overlay de erro "no meio" da tela é do ambiente de desenvolvimento (`react-error-overlay`, via `react-dev-utils`), não do React; some no build de produção ([[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]).
- Aula 03: o build gera os [[wiki/concepts/source-map|source maps]] automaticamente ([[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]).
