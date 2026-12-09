---
type: entity
title: "Ruby on Rails"
aliases: ['Rails', 'RoR']
date_created: 2026-10-14
date_updated: 2026-12-09
source_count: 2
tags: [framework, ruby, rails, historia]
skill: tech-mentor-frontend
status: draft
---

# Ruby on Rails

Framework de David Heinemeier Hansson (2004; demo "blog em 15 minutos"), ícone da era dos [[wiki/concepts/framework-web|frameworks]] ágeis. Influenciou Sass, Prototype/script.aculo.us, SproutCore/Ember e o [[wiki/concepts/pipeline-de-assets]].

## Rails e o monolito

Para a [[wiki/entities/shopify]] ([[wiki/sources/desconstruindo-o-monolito-shopify]]), o Rails favorece o monolito porque todo o código fica disponível globalmente na aplicação. Saída: reorganizar de `models/views/controllers` para componentes por domínio, cada um como mini app Rails, e medir fronteiras em runtime (não há `import` para analisar).

## Key sources

- [[wiki/sources/historia-do-front-end-akita-ep4]]
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — Rails favorece monolito; organização por domínio na Shopify
