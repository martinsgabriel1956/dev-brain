---
type: concept
title: "Componente de classe (React)"
aliases: ["class component", "componente baseado em classe", "class-based component", "extends Component"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 7
tags: [react, componente, componente-de-classe, legado, state, this]
skill: tech-mentor-frontend
status: draft
---

# Componente de classe (React)

Componente definido como classe que estende `React.Component`, com um método `render()` obrigatório que retorna JSX. Lê props em `this.props`, guarda state em `this.state` e o atualiza com [[wiki/concepts/setstate]]; tem métodos de ciclo de vida (`componentDidMount` etc., ver [[wiki/concepts/component-lifecycle]]).

**Até o React 16.8 (fev/2019)** era o único tipo de componente com state e ciclo de vida; funções eram "stateless". Com Hooks ([[wiki/concepts/useState]], [[wiki/concepts/custom-hooks]]), funções passaram a fazer tudo, e a documentação atual (react.dev) ensina só funções. Classes seguem suportadas; Error Boundaries ainda exigem uma `[skill: tech-mentor-frontend]` (`react-core.md`).

## O problema do `this`

Passar `onClick={this.handler}` entrega a função solta, e o `this` dentro dela fica `undefined`. Soluções: `bind` no constructor, campo-arrow (`handler = () => {...}`) ou arrow no JSX ([[wiki/concepts/this-javascript]], [[wiki/concepts/classes-javascript]]). Componentes funcionais não têm esse problema.

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

- Aula 05: o `App` gerado pelo CRA, `class App extends Component` com `render` obrigatório ([[wiki/sources/react-the-complete-guide-modulo-03-05-entendendo-o-basico-de-componentes]]).
- Aula 08 e PDF: classe = "container/inteligente/stateful"; funções "sempre que possível" ([[wiki/sources/react-the-complete-guide-modulo-03-08-criando-um-componente-funcional]]).
- Aula 13: `state` como campo de classe, lido com `this.state` ([[wiki/sources/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state]]).
- Aula 16: o curso segue com classes porque são "a sintaxe estabelecida" e Hooks "nem é certo" que vão vingar; vingaram ([[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]).
- Aula 17: stateful não depende mais de ser classe ([[wiki/sources/react-the-complete-guide-modulo-03-17-componentes-stateless-vs-stateful]]).
- Aula 22: só o `App` é classe, porque só ele gerencia state ([[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-03-05-entendendo-o-basico-de-componentes]]
- [[wiki/sources/react-the-complete-guide-modulo-03-08-criando-um-componente-funcional]]
- [[wiki/sources/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state]]
- [[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]
- [[wiki/sources/react-the-complete-guide-modulo-03-17-componentes-stateless-vs-stateful]]
- [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]], o error boundary precisa ser classe: usa state e o método de ciclo de vida `componentDidCatch`. Max reforça que em classe as props são `this.props` (`this.props.children`), assim como `this.state`. `[external]` Ainda em 2026 não há equivalente em hook para error boundaries; é o último uso corrente de classes no React, normalmente escondido atrás de `react-error-boundary`.

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]
