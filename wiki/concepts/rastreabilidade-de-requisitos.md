---
type: concept
title: "Rastreabilidade de requisitos"
aliases: ["matriz de rastreabilidade", "requirements traceability", "ticar os requisitos", "checklist de requisitos"]
date_created: 2026-11-24
date_updated: 2026-12-14
source_count: 2
tags: [levantamento-de-requisitos, rastreabilidade, fluxos, wireframe, escopo, dashboard]
skill: ux-ui-mentor
status: stub
---

# Rastreabilidade de requisitos

Ligar cada requisito à tela, fluxo ou funcionalidade que o atende, para que nenhum fique sem solução e nenhuma tela exista sem motivo. Na forma mais simples, é a checklist de [[wiki/entities/nasser|Násser]]: "conforme você for fazendo os fluxos, você olha lá para o seu levantamento de requisito e sai ticando [...] coloca um monte de checkbox lá [...] até você extinguir todo o levantamento de requisitos" ([[wiki/sources/frontpush-dashboards-wireframes-e-fluxos]]).

- **Quando:** entre o [[wiki/concepts/levantamento-de-requisitos]] e os [[wiki/concepts/wireframe|wireframes]]. Ele só passa para wireframe depois de "desenhou todos os fluxos".
- **Os dois sentidos:** requisito sem tela é furo; tela sem requisito é escopo inventado, que vale discutir com o cliente (inferência, alta).
- **Com nomes:** como cada fluxo tem nome ([[wiki/concepts/fluxos-bem-definidos]]), o requisito aponta para o fluxo; no Figma do [[wiki/entities/dash-class|DashClass]], as telas levam "etiquetas" com o fluxo a que pertencem.

Em projetos maiores, vira matriz formal (requisito × caso de uso × tela × teste) e serve também para a validação de aceite.

## Requisito → tarefa → commit no SDD

[[wiki/entities/balta]] usa a rastreabilidade como diferença central entre vibe coding (nenhuma) e [[wiki/concepts/spec-driven-development]]: requisitos numerados (RF01, RF02), tarefas com ID e origem (T01 vem da constituição, T02 de um RF), um commit por tarefa. Na fase de análise, a IA cruza constituição, spec, plano e tarefas e aponta requisito órfão e tarefa sem origem ("essa tarefa a IA inventou"). [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Key Sources

- [[wiki/sources/frontpush-dashboards-wireframes-e-fluxos]]: "vai desenhando e vai ticando"

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: rastreabilidade requisito → tarefa → commit e análise cruzada por IA
