---
type: concept
title: "Estilo inline no React (prop style)"
aliases: ["style prop", "estilos inline React", "inline styles", "style={{}}"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 5
tags: [frontend, react, css, estilo-inline, jsx]
skill: tech-mentor-frontend
status: stub
---

# Estilo inline no React (prop `style`)

No JSX, `style` recebe um **objeto JavaScript**, não uma string: propriedades em camelCase (`backgroundColor`), valores em string ou número (o React acrescenta `px` a números nas propriedades com unidade) `[external]`. O objeto é JS comum, então pode ser montado ou alterado por qualquer lógica antes do `return`, o que dá estilo dinâmico de graça.

- **Prós:** escopo no elemento; dinâmico; nada de arquivo extra.
- **Contras:** sem pseudo-classes (`:hover`), pseudo-elementos, media queries nem `@keyframes`; [[wiki/concepts/especificidade-css|especificidade]] máxima, difícil sobrescrever; objeto novo a cada render.
- **Saídas:** [[wiki/concepts/css-modules]], [[wiki/concepts/css-in-js]], Tailwind; ou variáveis CSS via `style={{ '--cor': x }}` combinadas com uma classe.

## No React: The Complete Guide (Maximilian Schwarzmüller)

- Módulo 03, aula 21: primeiro `style={style}` e o aviso de que hover é difícil ([[wiki/sources/react-the-complete-guide-modulo-03-21-entendendo-estilos-inline]]).
- Módulo 05, aulas 01 e 02: o dilema inline × global ([[wiki/sources/react-the-complete-guide-modulo-05-01-introducao]], [[wiki/sources/react-the-complete-guide-modulo-05-02-delineando-o-problema]]).
- Aula 03: `style.backgroundColor = 'red'` dentro do `if` ([[wiki/sources/react-the-complete-guide-modulo-05-03-definindo-estilos-dinamicamente]]).
- Aulas 05 e 06: o Radium estende o objeto com `':hover'` e `'@media ...'` ([[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]], [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-05-01-introducao]]
- [[wiki/sources/react-the-complete-guide-modulo-05-02-delineando-o-problema]]
- [[wiki/sources/react-the-complete-guide-modulo-05-03-definindo-estilos-dinamicamente]]
- [[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]
- [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]
