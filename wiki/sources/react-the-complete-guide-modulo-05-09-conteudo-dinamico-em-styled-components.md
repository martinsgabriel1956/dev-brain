---
type: source
title: "Conteúdo dinâmico em styled-components (React: The Complete Guide, módulo 05, aula 09)"
aliases: ["Max React módulo 05 aula 09", "styling-09-dynamic-content-in-styled-components", "props em styled-components"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, styled-components, css-in-js, estilo-dinamico, props, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Conteúdo dinâmico em styled-components (React: The Complete Guide, módulo 05, aula 09)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) refaz o botão verde/vermelho com [[wiki/entities/styled-components]]:

1. Passa uma prop qualquer: `<StyledButton alt={this.state.showPersons}>`.
2. No template literal, interpola uma **função que recebe as props**: `` background-color: ${props => props.alt ? 'red' : 'green'}; `` e, no `&:hover`, `${props => props.alt ? 'salmon' : 'lightgreen'}`. O `color: black` fica fixo.
3. No DevTools, cada variante vira uma **classe CSS diferente** no `<head>`, e a biblioteca troca a classe do botão conforme a condição.

## Key Claims

- "Isto, com as crases, é um template literal; é JavaScript normal, que no fim cria uma string."
- O pacote "vai passar as props que passamos ao botão para aquela função".
- styled-components é "um pacote que posso recomendar".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]
- [[wiki/entities/styled-components]]

## Concepts

- [[wiki/concepts/css-in-js]], [[wiki/concepts/template-literals]], [[wiki/concepts/props-react]], [[wiki/concepts/classname-dinamico-react]]

## Precisões e tensões com a wiki

- **`alt` vaza para o DOM:** `alt` é atributo HTML válido, então a v4 o repassa ao `<button>` e o React avisa sobre `true` em atributo não booleano. Desde a v5.1 a saída são *transient props* (`$alt`), que não chegam ao DOM `[external]` https://styled-components.com/docs/api#transient-props. Confiança média-alta.
- **"Template literal" e "tagged template":** a função interpolada só funciona porque a string vai para uma *tag* (`styled.button`); num template literal comum, a função seria convertida em texto ([[wiki/concepts/template-literals]]).
- **Mesmo padrão, outra ferramenta:** variantes por classe trocada é o que a aula 10 faz à mão com CSS Modules, e o que CVA organiza hoje `[skill: tech-mentor-frontend]`.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]
