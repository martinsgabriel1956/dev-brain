---
type: concept
title: "Multi-page application (MPA)"
aliases: ["MPA", "multi-page app", "aplicação multipágina", "site multipágina"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 1
tags: [mpa, spa, renderizacao, widgets, islands, react, frontend]
skill: tech-mentor-frontend
status: stub
---

# Multi-page application (MPA)

Aplicação em que cada rota é uma página HTML própria vinda do servidor: navegar é pedir outro documento e recarregar. É o modelo clássico da web (sites PHP, Rails, Django) e o oposto da [[wiki/concepts/single-page-application|SPA]], em que o servidor manda um HTML só e o JavaScript troca as telas ([[wiki/concepts/client-side-routing]]).

Numa MPA, frameworks de componentes entram como **widgets**: pedaços interativos (uma galeria, um carrinho) montados em pontos da página, cada um com seu próprio root. Os widgets não se conhecem, o que dificulta compartilhar estado entre eles.

## Hoje: islands e frameworks híbridos

O padrão "HTML do servidor + ilhas interativas" ganhou nome, **islands architecture** (Astro, Fresh): só os componentes interativos são hidratados, o resto é HTML puro, e o JS enviado cai muito. O custo é o mesmo apontado para os widgets: comunicação entre ilhas é difícil `[skill: tech-mentor-frontend]`. Frameworks como Next.js e React Router 7 misturam os dois mundos: HTML pronto por rota no primeiro acesso e navegação de SPA depois ([[wiki/concepts/renderizacao-ssr-vs-csr]], [[wiki/concepts/hydration]]). A View Transitions API também permite transições suaves entre páginas de MPA, sem JS de roteamento.

## No React: The Complete Guide

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]): `example.com` e `example.com/users` são "duas páginas diferentes"; o React entra "só para criar pequenos widgets", com várias chamadas a `ReactDOM.render`, e "os widgets individuais não sabem da existência uns dos outros". O código React "não vai mudar" entre MPA e SPA. Em 2017 ele recomendava SPA; o padrão de 2026 é híbrido.

## Key sources

- [[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]
