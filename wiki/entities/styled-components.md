---
type: entity
title: "styled-components"
aliases: ["styled components", "styled-components.com", "styled.div", "StyledButton"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 5
tags: [biblioteca, react, css, css-in-js, tagged-template]
skill: tech-mentor-frontend
status: stub
---

# styled-components

Biblioteca de [[wiki/concepts/css-in-js]] (2016, Glen Maddern e Max Stoiber) em que `` styled.button`css` `` é um tagged template ([[wiki/concepts/template-literals]]) que devolve um **componente React** já estilizado. O CSS é normal (kebab-case, `&:hover`, `@media`), vai para `<style>` no `<head>` com nomes de classe gerados, e `${props => ...}` cria variantes por props, cada uma com sua classe.

**Status:** v6 é a atual; em 2025 o mantenedor anunciou modo de manutenção e desaconselhou adoção nova, por causa do custo de runtime e da incompatibilidade com React Server Components `[external]` https://opencollective.com/styled-components/updates/thank-you. Confiança média. Citado de passagem em [[wiki/sources/frontpush-conceitos-gerais-react-interface-dinamica-spa-virtual-dom-jsx]] como parte do ecossistema React.

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 07: `npm install --save styled-components` (`^4.4.0` no anexo), `StyledDiv` em `Person.js` com a media query sem seletor ([[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]).
- Aula 08: classes geradas no DevTools, `StyledButton` com `&:hover` ([[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]]).
- Aula 09: `alt={this.state.showPersons}` e `${props => props.alt ? 'red' : 'green'}` ([[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]).
- Aulas 10 e 11: trocado por [[wiki/concepts/css-modules]], mas segue "opção válida" ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]], [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]
- [[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]]
- [[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]
- [[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]
- [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]
