---
type: source
title: "Definindo estilos dinamicamente (React: The Complete Guide, módulo 05, aula 03)"
aliases: ["Max React módulo 05 aula 03", "styling-03-setting-styles-dynamically", "estilo dinâmico React"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, estilo-inline, estilo-dinamico, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-03-definindo-estilos-dinamicamente.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Definindo estilos dinamicamente (React: The Complete Guide, módulo 05, aula 03)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) deixa o botão verde por padrão (`backgroundColor: 'green'`, `color: 'white'`) e, dentro do `if (this.state.showPersons)` que já monta a lista, faz `style.backgroundColor = 'red'`. O `style` continua `const`: só uma propriedade do objeto muda. Lição: "tudo é JavaScript"; o objeto pode ser editado por qualquer código antes de ir para `style={style}`.

## Key Claims

- "Esta parte entre as chaves pode ser qualquer expressão JavaScript."
- "Não atribuímos um novo valor, então ele ainda é uma constante, mas atribuímos um novo valor a uma das suas propriedades."
- "Você pode manipular o objeto style com qualquer código JavaScript que quiser."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]

## Concepts

- [[wiki/concepts/estilo-inline-react]], [[wiki/concepts/setstate]] (o `showPersons` no state), [[wiki/concepts/imutabilidade]]

## Precisões e tensões com a wiki

- **Mutar aqui é seguro** porque o objeto nasce a cada `render`; mutar um objeto de estilo compartilhado (fora do `render`, ou vindo de props) vazaria a mudança. A forma idiomática hoje é derivar sem mutar: `style={{ ...base, backgroundColor: show ? 'red' : 'green' }}` `[external]`. Confiança alta.
- **`const` não congela o objeto** ([[wiki/concepts/imutabilidade]]): a fala do Max está certa.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]]
