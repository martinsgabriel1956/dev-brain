---
type: source
title: "Criando um componente funcional (React: The Complete Guide, módulo 03, aula 08 + PDF de componentes)"
aliases: ["Max React módulo 03 aula 08", "base-syntax-08-creating-a-functional-component", "components.pdf", "Person.js"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, componente-funcional, arrow-function, export-default, jsx, componente-de-classe, maiuscula, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-08-criando-um-componente-funcional.md"
source_file_2: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-08-anexo-componentes.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Criando um componente funcional (React: The Complete Guide, módulo 03, aula 08 + PDF de componentes)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) cria o segundo componente do projeto:

1. **Pasta e arquivo com maiúscula:** `src/Person/Person.js`, nomeado pelo que o componente representa (convenção, não regra).
2. **Função em vez de classe:** a classe vai importar para state; "na maior parte do tempo" use uma função, porque "um componente é só uma função que retorna algum JSX".
3. **Sintaxe ES6:** `const person = () => { return <p>I'm a Person!</p> }`, com `const` (nunca é reatribuída) e [[wiki/concepts/arrow-functions|arrow function]] (vantagens com `this`). O nome da constante costuma vir em minúsculas.
4. **Duas coisas a mais:** `import React from 'react'` (o JSX vira `React.createElement`), sem `Component`; e `export default person`.
5. **Uso no `App`:** `import Person from './Person/Person'` (sem `.js`) com P maiúsculo, porque no JSX nomes minúsculos são reservados aos elementos HTML nativos. `<Person />` autofechado. No DOM aparece só o `<p>`, sem elemento do componente.

**PDF anexo (`components.pdf`):** componentes são "o bloco de construção central"; o app é uma árvore com um `App` na raiz; todo componente retorna JSX; JSX não é HTML (`className`). Duas formas: **funcional** ("de apresentação", "burro", "stateless": `const cmp = () => { return <div>some JSX</div> }`) e **de classe** ("container", "inteligente", "stateful": `class Cmp extends Component { render () {...} }`). "Use a 1) sempre que possível. É a melhor prática."

## Key Claims

- "Na sua forma mais simples, um componente é só uma função que retorna algum JSX."
- "No React, no JSX, todos os elementos que começam com caracteres minúsculos, como div ou h1, são reservados para os elementos HTML nativos."
- "Você poderia criar seu próprio componente que você chamasse de Div, com D maiúsculo, e então o React poderia usá-lo."
- "Não vemos nosso elemento personalizado, só vemos o parágrafo que estamos exportando na função, e é exatamente assim que deveria ser."
- PDF: "Você deveria usar a 1) [componente funcional] sempre que possível, porém. É a melhor prática."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/componentizacao]]
- [[wiki/concepts/componente-de-classe-react]]
- [[wiki/concepts/jsx]]
- [[wiki/concepts/arrow-functions]], [[wiki/concepts/var-let-const]], [[wiki/concepts/modulos-nodejs]]
- [[wiki/concepts/container-presenter]]: o PDF já antecipa "burro × inteligente" (aula 17)

## Precisões e tensões com a wiki

- **A recomendação envelheceu bem.** "Funções sempre que possível" é a regra atual, só que por outro motivo: com Hooks (React 16.8), funções também têm state, e a separação "funcional = stateless" do PDF não vale mais ([[wiki/concepts/componente-de-classe-react]]). Confiança alta.
- **Constante minúscula exportada (`person`) caiu em desuso.** O padrão atual é declarar com o nome do componente (`function Person()` ou `const Person = () =>`), porque o DevTools e as mensagens de erro usam esse nome, e o lint de Hooks exige maiúscula para reconhecer componente `[external]`. Confiança média-alta.
- **"Vantagens com `this`"** não se aplicam aqui: um componente funcional não usa `this`. A arrow é escolha de estilo; `function Person()` é igualmente válido e é o que o react.dev usa. Confiança alta.
- **Maiúscula é como o compilador decide:** minúscula vira string (`'person'`), maiúscula vira referência à variável ([[wiki/concepts/jsx]]).
- **`import React`** já não é necessário desde o React 17 ([[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]).

## Open Questions

- "Uma forma diferente de componente, ou de criar componentes, uma função melhor, uma simples função JavaScript": "a better function" soa como erro de ASR (talvez "a basic function"); traduzido literal.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-09-trabalhando-com-componentes]]
