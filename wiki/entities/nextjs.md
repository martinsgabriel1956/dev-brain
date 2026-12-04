---
type: entity
title: "Next.js"
aliases: ["Next", "Next.js", "NextJS", "next"]
date_created: 2026-11-30
date_updated: 2026-12-04
source_count: 4
tags: [react, framework, metaframework, vercel, ssr, rsc, app-router, cache]
skill: tech-mentor-frontend
status: stub
---

# Next.js

Metaframework de [[wiki/entities/react]] mantido pela [[wiki/entities/vercel]]. Implementa React Server Components, Server Actions e streaming no App Router. Renderização em [[wiki/concepts/renderizacao-ssr-vs-csr]].

- **Next 13 (App Router, 2023):** server components por padrão e `"use client"` para interatividade. Era o contexto de [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]].
- **Next ≤ 15:** cache implícito com `fetch` estendido (`next: { revalidate, tags }`) e `unstable_cache` para o resto. Muitas APIs `unstable`, beta e alfa. Por isso, segundo [[wiki/entities/diego-fernandes]], as atualizações eram "desanimadoras".
- **Next 16 (2025):** Cache Components (`cacheComponents: true`) com a diretiva `'use cache'`, `cacheLife`, `cacheTag`, `updateTag`, `revalidateTag(tag, profile)` e `'use cache: private'`. Ver [[wiki/concepts/use-cache-nextjs]]. `[skill: tech-mentor-frontend]` A mesma versão trouxe `proxy.ts` e Turbopack como padrão.
- **SSR com auth:** os cookies do usuário precisam ser repassados de `next/headers` para a requisição ao backend ([[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]).
- **Trade-off** `[skill: tech-mentor-frontend]`: ecossistema, SEO, ISR, streaming e integração com Vercel, contra a complexidade de cache e runtime e um ritmo de mudança alto. Em self-host, o cache fica em memória por instância e pede um `cacheHandler` compartilhado.

## Key Sources

- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: App Router do Next 13, client component para `useChat`.
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: SSR repassando headers com `next/headers`.
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: Cache Components, `use cache`, `updateTag`, `use cache: private`.

## No React: The Complete Guide (Maximilian Schwarzmüller)

No roteiro de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] (2017), módulo bônus: NextJS é "basicamente uma biblioteca construída sobre o React" que torna apps renderizados no servidor "moleza" ([[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]). Hoje é framework e faz muito mais que SSR.

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]
