---
type: concept
title: "Cache Invalidation"
aliases: []
date_created: 2026-09-22
date_updated: 2026-11-30
source_count: 4
tags: [cache-invalidation]
skill: tech-mentor-backend
status: stub
---

# Cache Invalidation

Stub criado durante sweep de lint (links quebrados) a partir de referências em 3 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/cache-stampede-invalidation]]: [[cache-invalidation]]
- Em [[wiki/sources/cache-strategies]]: [[cache-invalidation]]
- Em [[wiki/sources/cdn]]: [[cache-invalidation]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Tags no Next.js 16

`cacheTag` rotula, `revalidateTag(tag, 'max')` invalida em stale-while-revalidate e `updateTag` invalida com read-your-writes, dentro de Server Actions. O autor defende que a tag deve nomear a ação do usuário, não o recurso, mas a própria demo usa o nome do recurso. A questão fica aberta. Ver [[wiki/concepts/use-cache-nextjs]] e [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]].

## Key sources

- [[wiki/sources/cache-stampede-invalidation]]
- [[wiki/sources/cache-strategies]]
- [[wiki/sources/cdn]]
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: invalidação por tag no Next 16; tag por ação × por recurso
