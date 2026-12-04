---
type: concept
title: "className dinâmico no React"
aliases: ["classes dinâmicas React", "className condicional", "clsx", "classnames"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 4
tags: [frontend, react, css, classname, estilo-dinamico]
skill: tech-mentor-frontend
status: stub
---

# `className` dinâmico no React

`className` aceita **qualquer string** com classes separadas por espaço, então classes condicionais são só montagem de string: array + `push` + `join(' ')`, ternário, template literal, ou as bibliotecas `clsx`/`classnames` (`clsx('btn', { red: n <= 2, bold: n <= 1 })`) `[skill: tech-mentor-frontend]`. É o equivalente declarativo do `element.classList.add/remove` no DOM puro ([[wiki/concepts/classlist-javascript]]).

Com [[wiki/concepts/css-modules]], os itens do array passam a ser `classes.red` em vez de `'red'`; com [[wiki/concepts/css-in-js]] (styled-components), a troca de classe acontece por baixo, conforme as props.

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 04: `classes.push('red')` se `length <= 2`, `push('bold')` se `<= 1`, dois `if` independentes, `className={classes.join(' ')}` ([[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]]).
- Aula 09: o styled-components gera uma classe por variante e troca no botão ([[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]).
- Aula 10: `assignedClasses` com `classes.red`/`classes.bold` e `btnClass.push(classes.Red)` ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).
- Aula 11: `classes.Person` ([[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]]
- [[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]
- [[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]
- [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]
