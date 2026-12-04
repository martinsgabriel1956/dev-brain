---
type: source
title: "Entendendo o básico de componentes (React: The Complete Guide, módulo 03, aula 05)"
aliases: ["Max React módulo 03 aula 05", "base-syntax-05-understanding-component-basics"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, componente, componente-de-classe, componente-raiz, render, export-default, jsx, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-05-entendendo-o-basico-de-componentes.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo o básico de componentes (React: The Complete Guide, módulo 03, aula 05)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) disseca o `App.js` gerado pelo [[wiki/entities/create-react-app]]:

1. **Um componente raiz.** Dá para renderizar um `<h1>` direto no `index.js`, mas aí não há componente nenhum. O típico é um `render` só, de um componente raiz (`App`, nome livre), com o resto aninhado nele. Montar várias raízes em vários nós do HTML é possível, mas não é o uso comum ([[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]).
2. **Componente de classe** ([[wiki/concepts/componente-de-classe-react]]): `class App extends Component`, com `import React, { Component } from 'react'`. O método `render` é obrigatório porque o React o chama; o trabalho de todo componente é retornar "HTML" para o DOM. Uma segunda forma vem na aula 08.
3. **`export default App`** e `import App from './App'` no `index.js`; o nome do import é livre, mas a convenção é igual ao componente e ao arquivo ([[wiki/concepts/modulos-nodejs]]).
4. **`.js` ou `.jsx`:** o retorno não é HTML, é [[wiki/concepts/jsx|JSX]], açúcar sintático transpilado pelo build. Funciona nas duas extensões; a convenção (2017) é `.js`.

## Key Claims

- "Tipicamente, você renderiza um componente raiz [...] e dentro dele você aninharia todos os outros componentes."
- "Há uma tarefa importante que todo componente React tem que fazer: ele tem que retornar ou renderizar algum código HTML que possa ser renderizado no DOM."
- `import React` é "responsável, ou necessário, para renderizar qualquer coisa [...] no DOM; sempre precisamos importar isso num arquivo onde definimos um componente".
- "Isto não é HTML; parece, mas é JSX [...] esta talvez seja uma das coisas mais confusas."
- "A convenção hoje em dia é praticamente sempre usar arquivos .js."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]], [[wiki/entities/create-react-app]].

## Concepts

- [[wiki/concepts/componente-de-classe-react]] (criado neste ingest)
- [[wiki/concepts/componentizacao]]
- [[wiki/concepts/jsx]]
- [[wiki/concepts/classes-javascript]]
- [[wiki/concepts/modulos-nodejs]]

## Precisões e tensões com a wiki

- **Quem renderiza no DOM é o ReactDOM, não o `React`.** O `import React` era necessário porque o JSX compilava para `React.createElement` (aula 06); desde o novo JSX transform (React 17, 2020), nem isso: o compilador importa `react/jsx-runtime` sozinho ([[wiki/concepts/jsx]]). Confiança alta.
- **"Todo componente tem que retornar HTML"**: um componente também pode retornar `null` (não renderiza nada), string, número, array ou Fragment. Confiança alta.
- **`.js` × `.jsx` mudou de lado.** Com Vite, `.jsx`/`.tsx` é o padrão (o Vite não transforma JSX em `.js` por padrão), e em TypeScript o JSX exige `.tsx` `[skill: tech-mentor-frontend]`. Confiança alta.
- **Componente de classe é legado.** A documentação atual (react.dev) ensina só funções; classes seguem suportadas, e Error Boundaries ainda exigem classe ([[wiki/concepts/componente-de-classe-react]]). `[skill: tech-mentor-frontend]`
- **"Elemento HTML personalizado"**: mesma analogia da aula 02 do módulo 01, com a mesma ressalva: o React não cria elemento no DOM para o componente ([[wiki/sources/react-the-complete-guide-02-o-que-e-react]]).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]
