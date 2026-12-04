---
type: source
title: "Usando o Radium para media queries (React: The Complete Guide, módulo 05, aula 06)"
aliases: ["Max React módulo 05 aula 06", "styling-06-using-radium-for-media-queries", "StyleRoot"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, radium, media-query, design-responsivo, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Usando o Radium para media queries (React: The Complete Guide, módulo 05, aula 06)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) leva a media query do `Person.css` para o componente com [[wiki/entities/radium|Radium]]:

1. Em `Person.js`: `const style = { '@media (min-width: 500px)': { width: '450px' } }`, `style={style}` na div (que mantém `className="Person"`) e `export default Radium(person)`.
2. Erro: plugins que precisam de `addCSS` (media queries, keyframes) exigem **`StyleRoot`**. Solução: `import Radium, { StyleRoot } from 'radium'` e envolver a div `App` inteira no `<StyleRoot>`.
3. Resultado: até 500px as caixas ocupam 60%; acima, 450px fixos.

## Key Claims

- O style "vai sobrescrever a configuração da minha classe, pelas regras padrão do CSS, não por causa do Radium".
- Envolver o export basta para pseudosseletores; media queries e keyframes pedem `StyleRoot` na raiz.
- Radium é "uma forma de obter o melhor dos dois mundos: estilos com escopo e recursos avançados de CSS".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]
- [[wiki/entities/radium]]

## Concepts

- [[wiki/concepts/design-responsivo]] (media query), [[wiki/concepts/breakpoint]], [[wiki/concepts/keyframes-css]], [[wiki/concepts/especificidade-css]], [[wiki/concepts/css-in-js]]

## Precisões e tensões com a wiki

- **Por que `StyleRoot`:** media query não existe em atributo `style`. O Radium escreve essas regras numa tag `<style>` real que o `StyleRoot` mantém, e por isso o erro fala em `addCSS` `[external]` https://github.com/FormidableLabs/radium. Confiança média nos detalhes (`!important` nas regras geradas).
- **Inline vence a classe** por especificidade ([[wiki/concepts/especificidade-css]]): a fala está certa.
- **Mobile-first:** `min-width` + largura base em % segue o padrão de [[wiki/concepts/design-responsivo]].

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]
