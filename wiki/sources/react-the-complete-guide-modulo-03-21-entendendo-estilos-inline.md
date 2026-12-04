---
type: source
title: "Entendendo estilos inline (React: The Complete Guide, módulo 03, aula 21)"
aliases: ["Max React módulo 03 aula 21", "base-syntax-20-understanding-inline-styles", "style prop React"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, estilo-inline, style, camel-case, escopo, hover, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-21-entendendo-estilos-inline.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo estilos inline (React: The Complete Guide, módulo 03, aula 21)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) estiliza o botão `Switch Name` com **estilos inline**, a segunda forma:

1. **Objeto JS no `render`:** `const style = { backgroundColor: 'white', font: 'inherit', border: '1px solid blue', padding: '8px', cursor: 'pointer' }`. Propriedades em camelCase (`background-color` seria nome inválido, a menos que entre aspas); valores sempre strings. Ele esquece o `px` da borda e corrige.
2. **`style={style}`** no botão: é o atributo `style` normal, que no JSX recebe um objeto. `style` é constante do `render`, não propriedade da classe.
3. **Comparação:**
   - **Arquivo CSS:** sintaxe e poder totais, mas **global** (mudar `button` muda todos os botões do app).
   - **Inline:** escopo só no elemento, mas sem todo o CSS. Ex.: `:hover` é "bem difícil".
4. Um módulo posterior mostra o "caminho de ouro no meio": escopo **e** CSS completo.

## Key Claims

- "O que você também vê com frequência em apps React é que você na verdade projeta seus estilos em JavaScript."
- "Garanta que você envolve todos esses valores em aspas, porque estamos escrevendo JavaScript aqui; estes têm que ser strings."
- "Estilizar esse efeito de hover é bem difícil ao usar estilos inline."
- Use inline "sempre que quiser dar escopo a um estilo e garantir que ele só se aplique a este único elemento".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].

## Concepts

- [[wiki/concepts/css]]
- [[wiki/concepts/especificidade-css]]: inline vence a cascata
- [[wiki/concepts/pseudo-classe-css]]: o `:hover` que inline não alcança
- [[wiki/concepts/jsx]]

## Precisões e tensões com a wiki

- **Não precisa ser sempre string.** Para propriedades numéricas, o React acrescenta `px` a números: `padding: 8` vira `8px` (exceto as sem unidade, como `opacity`, `zIndex`, `flex`) `[external]`. Confiança alta.
- **Inline também perde media queries, pseudo-elementos e animações com `@keyframes`**, e um objeto criado no `render` é novo a cada render. Por isso a skill recomenda CSS Modules, Tailwind ou CSS-in-JS de zero runtime para escopo com CSS completo `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`). Confiança alta.
- **Especificidade:** estilo inline vence qualquer seletor (salvo `!important`), o que dificulta sobrescrever de fora ([[wiki/concepts/especificidade-css]]). Confiança alta.
- **"Não posso simplesmente usar style assim, não é uma propriedade de classe"**: a fala provavelmente era `this.style`; traduzido literal.
- **Ordem:** VTT `20`, aula 21 nesta wiki.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]
- O "módulo inteiro" prometido: [[wiki/sources/react-the-complete-guide-modulo-05-01-introducao]] a [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]] (Radium, styled-components, CSS Modules).
