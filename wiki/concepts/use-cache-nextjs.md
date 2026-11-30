---
type: concept
title: "use cache (Next.js Cache Components)"
aliases: ["use cache", "Cache Components", "cacheComponents", "cacheLife", "cacheTag", "updateTag", "use cache: private"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 1
tags: [nextjs, cache, cache-components, cache-invalidation, server-actions, react-server-components]
skill: tech-mentor-frontend
status: draft
---

# use cache (Next.js Cache Components)

O modelo de cache do [[wiki/entities/nextjs|Next.js]] 16 é **explícito**: com `cacheComponents: true`, o código é dinâmico por padrão, e você marca o que é cacheável com a diretiva `'use cache'` numa função, num componente, numa página ou no arquivo inteiro. O compilador gera a chave a partir dos argumentos. Esse modelo substitui o `fetch` estendido (`next: { revalidate, tags }`) e o `unstable_cache`.

## As peças

| API | O que faz |
|---|---|
| `'use cache'` | Cacheia o escopo. O padrão é ~15 min, e não pode ler `cookies()`/`headers()`. |
| `cacheLife(perfil)` | Escolhe o [[wiki/concepts/ttl]]: `seconds`, `minutes`, `hours`, `days`, `weeks`, `max`. |
| `cacheTag(...tags)` | Rotula a entrada de cache para invalidar depois. |
| `revalidateTag(tag, 'max')` | Invalida com semântica de [[wiki/concepts/stale-while-revalidate]]: o próximo acesso ainda recebe stale e dispara o refresh. Não re-renderiza a resposta da Server Action. A forma de 1 argumento está deprecada. |
| `updateTag(tag)` | *Read-your-writes*: expira e devolve a UI nova na resposta da própria Server Action. Só funciona em Server Actions. |
| `'use cache: private'` | Permite ler `cookies()`/`headers()`. O resultado fica só no navegador (sem cache no servidor em produção) e fica fora do shell estático. |

Dado não cacheado e lento precisa de `<Suspense>`. Sem a boundary, o Next acusa erro, porque a página inteira esperaria. É o PPR: shell estático e buracos dinâmicos em streaming ([[wiki/concepts/renderizacao-ssr-vs-csr]]).

## Escolhendo entre revalidateTag e updateTag

- **Quem fez a mudança precisa vê-la na hora** (trocou o avatar e o header já mostra o novo): `updateTag`.
- **Outros usuários podem ver a versão antiga por mais um ciclo** (catálogo, conteúdo editorial): `revalidateTag(tag, 'max')`.
- **Bloquear no dado fresco no próximo acesso**: `revalidateTag(tag, { expire: 0 })` `[external]`.

## Armadilhas

- **Dado por usuário em `'use cache'` sem o usuário na chave** vaza entre contas. Leia o cookie fora e passe o valor como argumento, ou use `private` `[skill: tech-mentor-frontend]`.
- **TTL curto sem deduplicação de miss** troca o problema de carga por [[wiki/concepts/cache-stampede]]: todos expiram juntos.
- **Self-host com várias réplicas:** o cache em memória é por instância. Sem `cacheHandler` compartilhado (Redis), cada réplica tem sua versão `[skill: tech-mentor-frontend]`.
- **Três mecanismos misturados** (`unstable_cache`, `fetch` cache e `use cache`) sem um mapa de invalidação ([[wiki/concepts/cache-invalidation]]).

## Fontes externas

- [revalidateTag](https://nextjs.org/docs/app/api-reference/functions/revalidateTag), [updateTag](https://nextjs.org/docs/app/api-reference/functions/updateTag), [use cache: private](https://nextjs.org/docs/app/api-reference/directives/use-cache-private), [upgrade para v16](https://nextjs.org/docs/app/guides/upgrading/version-16).

## Key Sources

- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: demo completa, da Suspense boundary ao `use cache: private` com cookies.
