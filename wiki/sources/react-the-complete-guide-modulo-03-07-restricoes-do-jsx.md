---
type: source
title: "Restrições do JSX (React: The Complete Guide, módulo 03, aula 07)"
aliases: ["Max React módulo 03 aula 07", "base-syntax-07-jsx-restrictions"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, jsx, classname, elemento-raiz, fragment, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-07-restricoes-do-jsx.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Restrições do JSX (React: The Complete Guide, módulo 03, aula 07)

## TL;DR

Aula de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) com duas restrições do [[wiki/concepts/jsx]]:

1. **`className`:** `class` é palavra reservada do JS. As tags (`div`, `h1`) são fornecidas pelo React, que define os atributos aceitos; no DOM final, `className` vira `class`.
2. **Um elemento raiz:** retornar um `<h1>` ao lado da `div` não compila. O React 16 "afrouxou" isso, mas a boa prática é um elemento raiz por componente, onde também vai a classe de estilo do componente. Os parênteses no `return` só permitem escrever o JSX em várias linhas.

Ele acrescenta um `<p>This is really working</p>` dentro da raiz.

## Key Claims

- "class [...] não pode ser usada porque é uma palavra reservada em JavaScript."
- "Não estamos usando as tags HTML reais, o React as está convertendo por trás dos panos, e o React define os atributos [...] que podemos definir."
- "Nossa expressão JSX tem que ter um elemento raiz. Agora, com o React 16, isso meio que foi afrouxado."
- "Tipicamente você quer estilizar seus componentes e quer adicionar a classe CSS que é responsável pelo estilo ao elemento raiz."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/jsx]]
- [[wiki/concepts/atributos-vs-propriedades-dom]]: `className` é o nome da propriedade do DOM

## Precisões e tensões com a wiki

- **O "afrouxamento" do React 16** é duplo: no 16.0, um componente pode retornar um array (cada item com `key`); no 16.2, o Fragment (`<React.Fragment>` ou `<>...</>`) agrupa sem criar nó no DOM ([[wiki/concepts/jsx]]). Confiança alta.
- **Raiz única = expressão única.** A restrição não é estilística: JSX vira uma chamada de função, e uma função só retorna um valor. O Fragment resolve sem `div` extra. Confiança alta.
- **Por que `className`:** além de `class` ser reservada, o nome bate com a propriedade `element.className` do DOM; o mesmo vale para `htmlFor`. No React 16+, `class` passa com aviso ([[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]). Confiança média-alta.

## Open Questions

- "Como não é um arquivo JavaScript e como é JavaScript": contradição na fala; o sentido provável é "não é um arquivo HTML". Traduzido como está.
- "Estilizar seus opponents" na legenda é "componentes" (ASR).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-08-criando-um-componente-funcional]]
