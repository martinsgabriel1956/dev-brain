---
type: entity
title: "Radium"
aliases: ["radium", "FormidableLabs Radium", "StyleRoot"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [biblioteca, react, css, css-in-js, estilo-inline, descontinuado]
skill: tech-mentor-frontend
status: stub
---

# Radium

Biblioteca da Formidable (FormidableLabs) que estende os **estilos inline do React** com `:hover`, `:focus`, `:active` e `@media`. Funciona como [[wiki/concepts/higher-order-component]]: `export default Radium(Componente)`. Media queries e keyframes exigem o `<StyleRoot>` na raiz, onde ela escreve uma tag `<style>`. Primeira geração de [[wiki/concepts/css-in-js]].

**Status:** repositório arquivado, sem manutenção `[external]` https://github.com/FormidableLabs/radium. Não usar em projeto novo.

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 05: `npm install --save radium` (`^0.19.4` no anexo), `':hover'` no objeto e `style[':hover']` no `if`; "todos os pseudosseletores são suportados" (não são) ([[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]).
- Aula 06: `'@media (min-width: 500px)'` e o erro que pede `StyleRoot` ([[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]).
- Aula 07: removido em favor do [[wiki/entities/styled-components]] ([[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]
- [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]
- [[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]
