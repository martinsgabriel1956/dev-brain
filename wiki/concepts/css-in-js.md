---
type: concept
title: "CSS-in-JS"
aliases: ["CSS in JS", "CSS em JavaScript", "styled components (padrão)"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 5
tags: [frontend, css, css-in-js, react, styled-components, runtime]
skill: tech-mentor-frontend
status: stub
---

# CSS-in-JS

Família de bibliotecas em que o estilo é escrito **dentro do JavaScript**, colado ao componente, com escopo automático e valores dinâmicos vindos de props. Três gerações:

1. **Inline turbinado** ([[wiki/entities/radium]], 2015): objetos de estilo inline com `:hover` e `@media` simulados por eventos e tags `<style>`.
2. **Runtime com classes geradas** ([[wiki/entities/styled-components]], Emotion): CSS de verdade num tagged template, injetado em `<style>` no `<head>` com nomes de classe gerados; cada variante de props vira outra classe.
3. **Zero runtime** (Vanilla Extract, Panda CSS, StyleX, Linaria): a sintaxe em JS/TS é extraída para arquivos `.css` no build; dinâmico só via variáveis CSS `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`).

**Por que a segunda geração perdeu força:** custo de gerar estilos durante o render e incompatibilidade com React Server Components; o styled-components entrou em modo de manutenção em 2025 `[external]`. O [[wiki/entities/radix-ui|Stitches]], de [[wiki/entities/pedro-duarte]], também foi descontinuado.

**Crítica do Max (aula 10):** incha os arquivos JS e o editor completa pior CSS dentro de strings; prefere [[wiki/concepts/css-modules]].

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aulas 05 e 06: Radium, `':hover'`, `'@media (min-width: 500px)'` e `StyleRoot` ([[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]], [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]).
- Aulas 07 a 09: `styled.div`, `styled.button`, `&:hover`, classes no `<head>` e `${props => ...}` ([[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]], [[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]], [[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]
- [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]
- [[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]
- [[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]]
- [[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]
