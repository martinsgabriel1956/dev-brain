---
type: concept
title: "Higher-order component (HOC)"
aliases: ["HOC", "componente de ordem superior", "higher order component"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 2
tags: [frontend, react, padrao, componentes, hoc]
skill: tech-mentor-frontend
status: stub
---

# Higher-order component (HOC)

Função que **recebe um componente e devolve outro** que o envolve e injeta comportamento ou props: `export default withAlgo(Componente)`. É a [[wiki/concepts/funcao-de-ordem-superior]] aplicada a componentes. Exemplos clássicos: `connect` do Redux, `withRouter` do React Router, `Radium(App)`.

**Hoje:** custom hooks substituíram a maior parte dos HOCs (sem "wrapper hell", sem colisão de props), e a documentação atual do React os trata como padrão legado `[external]` https://legacy.reactjs.org/docs/higher-order-components.html. Confiança alta.

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 05: `export default Radium(App)` e `Radium(person)`, "só um componente envolvendo seu componente, [...] injetando alguma funcionalidade extra"; o curso promete criar HOCs no projeto mais adiante ([[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]], Max chama `ErrorBoundary` de "higher-order component", "um componente que simplesmente envolve um componente". Pela definição desta página não é: `ErrorBoundary` não é função que recebe e devolve componente, é um componente que envolve filhos via [[wiki/concepts/children-react]]. Um HOC de verdade seria `withErrorBoundary(Person)`, que a biblioteca `react-error-boundary` oferece `[external]`.

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]
