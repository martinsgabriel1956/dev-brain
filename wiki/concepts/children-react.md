---
type: concept
title: "children (React)"
aliases: ["props.children", "children prop", "conteúdo entre as tags"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 2
tags: [react, props, children, composicao]
skill: tech-mentor-frontend
status: stub
---

# children (React)

Prop que o JSX preenche com o que vem entre a tag de abertura e a de fechamento de um componente: `<Card><p>oi</p></Card>` chega ao `Card` como `props.children`. Pode ser texto, elementos, componentes, arrays ou até uma função (render props). Sem conteúdo entre as tags, a prop não existe (`undefined`); `undefined`, `null` e booleanos não renderizam nada.

É o mecanismo de composição do React: um componente "moldura" (layout, modal, cartão) recebe o conteúdo sem conhecê-lo. Variações: várias "slots" como props nomeadas (`header`, `footer`), o *slots pattern* da skill `[skill: tech-mentor-frontend]` (`react-core.md`). Ver [[wiki/concepts/heranca-vs-composicao]], [[wiki/concepts/compound-components]].

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

`<Person name="Manu" age="29">My Hobbies: Racing</Person>` e `<p>{props.children}</p>` no `Person`. Max e Stephanie, sem conteúdo, geram um `<p>` vazio. Atributos para dados; `children` para conteúdo estruturado ([[wiki/sources/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children]]).

Também em [[wiki/concepts/props-react]] (NLW #2, `PageHeader` com `props.children`).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children]]

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]], o `ErrorBoundary` devolve `this.props.children` no caso normal: "o que quer que envolvamos dentro do `ErrorBoundary`". É o padrão de componente envolvente por composição.

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]
