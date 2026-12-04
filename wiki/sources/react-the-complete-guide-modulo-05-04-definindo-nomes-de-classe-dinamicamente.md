---
type: source
title: "Definindo nomes de classe dinamicamente (React: The Complete Guide, módulo 05, aula 04)"
aliases: ["Max React módulo 05 aula 04", "styling-04-setting-class-names-dynamically", "className dinâmico"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, classname, estilo-dinamico, array, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Definindo nomes de classe dinamicamente (React: The Complete Guide, módulo 05, aula 04)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) colore o parágrafo "This is really working!" conforme sobram pessoas:

1. Cria em `App.css` as classes globais `.red { color: red }` e `.bold { font-weight: bold }`.
2. Monta `const classes = []`; `if (persons.length <= 2) classes.push('red')`; `if (persons.length <= 1) classes.push('bold')`. São dois `if`, não `else if`, para os dois rodarem.
3. `className={classes.join(' ')}`: `className` aceita qualquer string com classes separadas por espaço.

## Key Claims

- `let` "é só a versão ES6 de var, mas podemos usar const aqui, porque nunca estou atribuindo um novo valor".
- "Você pode atribuir qualquer coisa que seja uma string válida a className, e ela vai então ser tratada como uma lista de classes CSS."
- "Tudo é só JavaScript."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]

## Concepts

- [[wiki/concepts/classname-dinamico-react]], [[wiki/concepts/css]], [[wiki/concepts/seletores-css]], [[wiki/concepts/classlist-javascript]] (o equivalente no DOM puro)

## Precisões e tensões com a wiki

- **`let` não é "só a versão ES6 de var":** tem escopo de bloco e zona morta temporal ([[wiki/concepts/escopo-javascript]]). Confiança alta.
- **Lapsos na fala:** "só queremos fazer isso se for menos de uma pessoa" e "se isto for menor que dois" (o código é `<= 1` e `<= 2`); traduzidos literalmente.
- **Na prática:** `clsx`/`classnames` fazem o `push` + `join` com objeto de condições: `clsx('a', { red: n <= 2, bold: n <= 1 })` `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`).
- **Ainda global:** `.red` e `.bold` vazam para o app todo; a aula 10 os troca por `classes.red` e `classes.bold`.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]
