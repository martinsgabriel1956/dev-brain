---
type: entity
title: "Vue.js"
aliases: ["Vue", "Vue 3", "Vue.js"]
date_created: 2026-11-12
date_updated: 2026-12-04
source_count: 10
tags: [frontend, framework, javascript, vue, reatividade]
skill: tech-mentor-frontend
status: stub
---

# Vue.js

Framework JavaScript de UI. Usa [[wiki/concepts/virtual-dom]] na renderização e reatividade por proxies (`ref`/`reactive`), parecida com [[wiki/concepts/signals]] ([[wiki/sources/10-conceitos-internos-frameworks-frontend]]). A linha atual é a 3.x (3.5.45 no npm em 12/11/2026, [external](https://registry.npmjs.org/vue/latest)).

## Ambiente e criação de projeto

Pré-requisitos: [[wiki/entities/nodejs]] e um [[wiki/concepts/gerenciador-de-pacotes]]. O caminho oficial atual é `npm create vue@latest` (`create-vue`, com Vite). O Vue CLI (`@vue/cli`, comando `vue`) está em modo de manutenção ([external](https://cli.vuejs.org/guide/)), embora cursos ainda o ensinem ([[wiki/sources/configurando-ambiente-vue-node-npm-vue-cli]]). O número que `vue --version` mostra é do CLI, não do framework. Ver [[wiki/concepts/scaffolding-de-projeto]].

Em [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]], o Vue é citado com o React como framework cheio de arrow functions. No Vue (Options API), `methods` e `computed` escritos como arrow perdem o `this` do componente ([[wiki/concepts/arrow-functions]]).

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], o Vue aparece ao lado do React como framework em que a desestruturação "é muitíssimo utilizad[a]".

## Key sources

- [[wiki/sources/configurando-ambiente-vue-node-npm-vue-cli]]
- [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]]
- [[wiki/sources/10-conceitos-internos-frameworks-frontend]]
- [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]]: FrontPUSH, JavaScript aula 04: arrow functions e o this do Vue
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: citado como motivo da desestruturação
- [[wiki/sources/frontpush-spa-metodos-tradicional-vs-spa-json-api-multiplos-clientes]]: FrontPUSH, React aula 04: citado com o React como biblioteca do método SPA
- [[wiki/sources/frontpush-spa-componentes-estrutura-app-js-componentizacao]]: FrontPUSH, React aula 05: o esquema de HTML, CSS e JS por componente lembra o single-file component

## No React: The Complete Guide (Maximilian Schwarzmüller)

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] cita o Vue.js como a alternativa ao React, junto do Angular, e recomenda testar os dois ([[wiki/sources/react-the-complete-guide-06-alternativas-ao-react]]); a busca na Udemy usada como exemplo de componentes é por Vue.js ([[wiki/sources/react-the-complete-guide-03-apps-web-reais-com-react]]). SPA e MPA valem igualmente para React, Angular e Vue ([[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-03-apps-web-reais-com-react]]
- [[wiki/sources/react-the-complete-guide-06-alternativas-ao-react]]
- [[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]
