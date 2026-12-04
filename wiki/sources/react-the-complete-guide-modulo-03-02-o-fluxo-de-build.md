---
type: source
title: "O fluxo de build (React: The Complete Guide, módulo 03, aula 02)"
aliases: ["Max React módulo 03 aula 02", "base-syntax-02-the-build-workflow", "build workflow React"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, build, webpack, babel, npm, bundler, transpilacao, autoprefixer, linting, dev-server, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-02-o-fluxo-de-build.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# O fluxo de build (React: The Complete Guide, módulo 03, aula 02)

## TL;DR

Aula teórica de 8 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]): por que um projeto React real precisa de mais do que os dois `<script>` do [[wiki/entities/codepen|CodePen]], e com que ferramentas.

**Por quê:**
1. **Otimizar:** entregar o menor código possível, para performance.
2. **Usar JS de próxima geração** (ES6+), "o padrão de fato no React", e ainda rodar em navegadores que não o suportam. O dropdown de pré-processador Babel do CodePen já fazia isso escondido, e é o que habilita o [[wiki/concepts/jsx]].
3. **Produtividade:** autoprefixação de CSS ([[wiki/concepts/prefixo-de-fornecedor]]) e [[wiki/concepts/linter|linting]].

**Como:**
1. **Gerenciador de dependências:** [[wiki/entities/npm|npm]] (ou yarn). React, ReactDOM e as próprias ferramentas de build são dependências.
2. **Bundler:** [[wiki/entities/webpack]], "o padrão de fato". Escreve-se código em muitos arquivos focados e entrega-se poucos, porque navegadores antigos não suportam arquivos divididos e milhares de requisições custam caro ([[wiki/concepts/bundler]]).
3. **Compilador:** [[wiki/entities/babel|Babel]] com presets, plugado no webpack ([[wiki/concepts/transpilador]]).
4. **Servidor de desenvolvimento:** abrir o HTML com duplo clique usa `file://` e não emula o servidor real.

Tudo isso vem pronto, "com zero configuração", numa ferramenta oficial do time do React (o [[wiki/entities/create-react-app]], aula 03). Há um módulo no fim do curso para montar o build do zero.

## Key Claims

- "É o padrão de fato para React usar todos esses recursos de próxima geração, porque o código fica mais enxuto, mais fácil de ler, mais rápido, menos propenso a erros."
- "Não são tantos os navegadores que suportam todos esses recursos de próxima geração. É por isso que precisamos de um fluxo de build que de fato compile esses recursos."
- "Navegadores nem suportam arquivos divididos, navegadores mais antigos pelo menos não suportam, e também poderia [...] não ser tão ótimo fazer milhares de requisições."
- Webpack "não só empacota arquivos, ele também nos permite aplicar algumas outras etapas de build antes de fazer esse bundling".
- Abrir o HTML com duplo clique "usaria o protocolo file e não emularia corretamente o app rodando como ele roda num servidor web".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].
- [[wiki/entities/webpack]] e [[wiki/entities/npm]] (criados neste ingest), [[wiki/entities/babel]], [[wiki/entities/create-react-app]], [[wiki/entities/codepen]], [[wiki/entities/jsbin]], [[wiki/entities/nodejs]].

## Concepts

- [[wiki/concepts/bundler]]
- [[wiki/concepts/transpilador]]
- [[wiki/concepts/prefixo-de-fornecedor]]
- [[wiki/concepts/linter]]
- [[wiki/concepts/single-page-application]], [[wiki/concepts/multi-page-application]]

## Precisões e tensões com a wiki

- **Datado: "webpack é o padrão de fato".** Era em 2017. Hoje, o padrão para SPA é o Vite (dev server sem bundle, servindo módulos ES nativos; build com Rollup, migrando para Rolldown), e o Next.js usa Turbopack `[skill: tech-mentor-frontend]` ([[wiki/concepts/bundler]]). Confiança alta.
- **"Navegadores não suportam arquivos divididos"** deixou de valer pouco depois da gravação: módulos ES nativos chegaram em 2017–2018 (Chrome 61, Safari 10.1, Firefox 60, Edge 16) `[external]`, ver [[wiki/sources/react-the-complete-guide-modulo-02-04-exports-e-imports]]. O argumento das muitas requisições continua, e é por isso que o build de produção ainda empacota. Confiança alta.
- **Transpilar ES6 já não é o motivo principal.** Os navegadores atuais rodam ES2015+ nativamente; o build segue necessário por JSX, TypeScript, minificação e tree shaking. Inferência.
- **A ferramenta "oficialmente recomendada"** era o create-react-app, descontinuado em fev/2025 ([[wiki/entities/create-react-app]]).

## Raw quotes

- "O CodePen [...] ou o JSBin [...] são na verdade mais playgrounds do que ambientes de trabalho reais para projetos reais."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-03-usando-create-react-app]]
