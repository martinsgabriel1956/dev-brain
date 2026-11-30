---
type: concept
title: "Stale While Revalidate"
aliases: []
date_created: 2026-09-22
date_updated: 2026-11-30
source_count: 3
tags: [stale-while-revalidate]
skill: tech-mentor-backend
status: stub
---

# Stale While Revalidate

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/cache-stampede-invalidation]]: [[stale-while-revalidate]]
- Em [[wiki/sources/cache-strategies]]: [[stale-while-revalidate]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## revalidateTag no Next.js 16

`revalidateTag(tag, 'max')` é stale-while-revalidate: o próximo acesso ainda recebe o dado antigo e dispara a atualização em segundo plano. Para quem precisa ver a própria escrita, o Next criou o `updateTag`. Ver [[wiki/concepts/use-cache-nextjs]] e [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]].

## Key sources

- [[wiki/sources/cache-stampede-invalidation]]
- [[wiki/sources/cache-strategies]]
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: `revalidateTag(tag, 'max')` como SWR
