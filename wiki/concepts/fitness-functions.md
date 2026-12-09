---
type: concept
title: "Fitness Functions"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-09
source_count: 5
tags: [fitness-functions]
skill: tech-mentor-backend
status: stub
---

# Fitness Functions

Stub criado durante sweep de lint (links quebrados) a partir de referências em 3 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/architecture-fitness-functions]]: [[wiki/concepts/fitness-functions]]
- Em [[wiki/sources/checklist-solutions-architect]]: [[wiki/concepts/fitness-functions]]
- Em [[wiki/sources/evolutionary-architecture]]: [[wiki/concepts/fitness-functions]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Caso real: Wedge (Shopify)

O [[wiki/entities/wedge-shopify|Wedge]] ([[wiki/sources/desconstruindo-o-monolito-shopify]]) é uma fitness function de acoplamento medida em runtime: grafo de chamadas capturado pelos tracepoints do Ruby no CI, mais associações ActiveRecord e herança. Associação entre componentes sempre viola; chamada só ao que é público. Em vez de quebrar o build, dá um score por componente para acompanhar o progresso.

## Key sources


- [[wiki/sources/pilares-desenvolvimento-com-ia-contrato-de-revisao-waves]] — aplicação prática em contrato de revisão: scripts que falham se houver regra de negócio no controller, repositório na camada errada, dependência circular ou arquivos fora da organização arquitetural
- [[wiki/sources/architecture-fitness-functions]]
- [[wiki/sources/checklist-solutions-architect]]
- [[wiki/sources/evolutionary-architecture]]
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — Wedge: fitness function de acoplamento com score por componente
