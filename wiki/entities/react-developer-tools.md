---
type: entity
title: "React Developer Tools"
aliases: ["React DevTools", "react-devtools", "extensão React DevTools", "aba Components", "aba Profiler"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 2
tags: [ferramenta, react, devtools, debugging, extensao, frontend]
skill: tech-mentor-frontend
status: stub
---

# React Developer Tools

Extensão gratuita do navegador (Chrome, Firefox, Edge), mantida pela equipe do [[wiki/entities/react]] no repositório do próprio React `[external]`. Adiciona ao [[wiki/entities/chrome-devtools]] duas abas: **Components**, com a árvore de componentes, props, state e hooks, e **Profiler**, que grava renders.

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]: instalação pela Chrome Web Store, reiniciar o Chrome, aba Components com [[wiki/concepts/props-react|props]] e state do `App` e de cada `Person`, logar o componente no console, pular para o nó no Elements ou para o código em Sources, seletor que acha o componente a partir do DOM, e edição ao vivo de props (`age`) e state (`showPersons`). Recapitulado em [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]].

## Além da aula

- **Profiler:** por que cada componente renderizou e quanto custou; base para decidir [[wiki/concepts/react-memo]] `[skill: tech-mentor-frontend]` (`frameworks/react-performance.md`). Também mostra onde o React Compiler não conseguiu otimizar.
- `[external]` "Highlight updates when components render" pisca os componentes que re-renderizam; `$r` no console é o componente selecionado; existe a versão standalone (`react-devtools` no npm) para React Native.

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]: React: The Complete Guide, módulo 06, aula 04: Components, inspeção e edição de props e state
- [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]: React: The Complete Guide, módulo 06, aula 06: recapitulação
