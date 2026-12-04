---
type: source
title: "Adicionando e usando o Radium (React: The Complete Guide, módulo 05, aula 05)"
aliases: ["Max React módulo 05 aula 05", "styling-05-adding-and-using-radium", "Radium hover"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, radium, estilo-inline, hover, higher-order-component, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Adicionando e usando o Radium (React: The Complete Guide, módulo 05, aula 05)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) instala o [[wiki/entities/radium|Radium]] (`npm install --save radium`) para ter `:hover` em estilos inline:

1. `import Radium from 'radium'` e `export default Radium(App)`. Envolver o export é um **higher-order component**: um componente que envolve o seu e injeta funcionalidade (aqui, o parse dos estilos). Vale para classe e função (`Radium(person)`).
2. No objeto `style`, a chave `':hover': { backgroundColor: 'lightgreen', color: 'black' }`, entre aspas porque `:` não é válido em nome de propriedade.
3. No `if`, `style[':hover'] = { backgroundColor: 'salmon', color: 'black' }`, com colchetes. `lightred` não pegou porque não existe; `salmon` sim.

## Key Claims

- "Hover não é uma propriedade CSS."
- O Radium "nos permite usar estilos inline com pseudosseletores e media queries".
- "Todos os pseudosseletores são suportados."
- "Agora você tem o melhor dos dois mundos": pseudosseletores e estilos com escopo editáveis no JS.

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]
- [[wiki/entities/radium]], [[wiki/entities/npm]], [[wiki/entities/visual-studio-code]] (terminal integrado)

## Concepts

- [[wiki/concepts/estilo-inline-react]], [[wiki/concepts/pseudo-classe-css]], [[wiki/concepts/higher-order-component]], [[wiki/concepts/css-in-js]]

## Precisões e tensões com a wiki

- **Não são "todos" os pseudosseletores:** o README do Radium lista só `:hover`, `:focus` e `:active` (mais `@media`); ele os simula com eventos de mouse e foco, não com CSS `[external]` https://github.com/FormidableLabs/radium. Confiança alta.
- **Radium está abandonado:** o repositório foi arquivado e não é mantido `[external]` (mesma URL). Confiança média quanto à data. Não usar em projeto novo.
- **`lightred` de fato não existe** entre as cores nomeadas do CSS (há `lightcoral`, `lightpink`, `lightsalmon`) `[external]`. Confiança alta.
- **HOC hoje:** Hooks substituíram a maior parte dos HOCs ([[wiki/concepts/higher-order-component]]).
- **`--save`** é padrão desde o npm 5 ([[wiki/entities/npm]]).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]
