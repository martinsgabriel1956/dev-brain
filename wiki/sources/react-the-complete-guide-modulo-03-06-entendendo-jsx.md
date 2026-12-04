---
type: source
title: "Entendendo o JSX (React: The Complete Guide, módulo 03, aula 06)"
aliases: ["Max React módulo 03 aula 06", "base-syntax-06-understanding-jsx", "JSX e React.createElement"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, jsx, react-createelement, classname, babel, transpilacao, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-06-entendendo-jsx.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo o JSX (React: The Complete Guide, módulo 03, aula 06)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) comenta o JSX do `App` e reescreve o mesmo retorno com `React.createElement`:

1. **Assinatura:** `createElement(tipo, configuração, ...filhos)`. Tipo é uma tag (`'div'`) ou um componente importado; configuração é um objeto ou `null`; filhos são quantos argumentos vierem.
2. **Pegadinha:** `createElement('div', null, 'h1', 'Hi, I\'m a React App!!!')` gera uma `div` com **dois nós de texto**: a string `'h1'` é texto, não elemento.
3. **Aninhar:** o filho tem que ser outro `React.createElement('h1', null, 'Does this work now?')`.
4. **Classe:** o estilo só volta com `{className: 'App'}` na configuração.
5. **Conclusão:** esse código é "o equivalente exato" do JSX e é para ele que o build compila. Por isso o `import React` é necessário mesmo sem usá-lo. Escrever assim é trabalhoso; o JSX existe para isso, mas "embora pareça HTML, não é".

## Key Claims

- "createElement é um método e recebe três argumentos; na verdade, ele recebe uma quantidade infinita de argumentos, mas pelo menos três."
- "h1 aqui é interpretado como texto, não é renderizado como elemento."
- "O código que acabamos de escrever [...] é o equivalente exato deste código JSX, e é de fato para isto que este código aqui vai ser compilado."
- "É o motivo pelo qual precisamos importar o React, mesmo não o usando nada ao usar esta sintaxe."
- "Embora pareça HTML, não é. Isto é JavaScript no fim."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]], [[wiki/entities/babel]], [[wiki/entities/chrome-devtools]], [[wiki/entities/visual-studio-code]].

## Concepts

- [[wiki/concepts/jsx]]
- [[wiki/concepts/transpilador]]
- [[wiki/concepts/virtual-dom]]: o retorno de `createElement` é um objeto descrevendo a UI
- [[wiki/concepts/criacao-de-elementos-dom]]: o `document.createElement` do DOM, que não é o mesmo

## Precisões e tensões com a wiki

- **"Pelo menos três argumentos" está errado.** Só o tipo é obrigatório: `React.createElement('div')` é válido; configuração e filhos são opcionais. Confiança alta.
- **Saída atual do compilador.** Com o JSX transform do React 17 em diante, o Babel/esbuild gera `_jsx('div', { className: 'App', children: ... })` de `react/jsx-runtime`, e os filhos vão dentro das props. `createElement` continua existindo, mas o `import React` deixou de ser obrigatório ([[wiki/concepts/jsx]]). Confiança alta.
- **Concorda com a wiki:** FrontPUSH (aula 06) e NLW #1 (dia 3) mostram o mesmo JSX → `createElement` ([[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]]).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-07-restricoes-do-jsx]]
