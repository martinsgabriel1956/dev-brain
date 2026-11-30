---
type: source
title: "Next.js 16: Cache Components, use cache, updateTag e use cache: private (Diego Fernandes)"
aliases: ["next 16 use cache rocketseat", "cache components next 16", "updateTag vs revalidateTag", "use cache private cookies"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/nextjs-16-cache-components-use-cache-diego-fernandes.md
source_url: ""
author: "Diego Fernandes (Rocketseat)"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [nextjs, next-16, cache-components, use-cache, cachelife, cachetag, revalidatetag, updatetag, use-cache-private, server-actions, server-components, suspense, react, cache-invalidation, stale-while-revalidate, vercel-workflows, rocketseat, frontend]
skill: tech-mentor-frontend
status: stable
---

## TL;DR

Vídeo de [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/entities/rocketseat|Rocketseat]]) sobre o novo modelo de cache do [[wiki/entities/nextjs|Next.js]] 16, gravado poucas semanas depois do React 19.2.

**A tese:** desde o App Router, o cache do Next era confuso: `fetch` estendido com `next: { revalidate, tags }` para chamadas `fetch` e `unstable_cache` para todo o resto. O Next 16 troca isso por uma diretiva, [[wiki/concepts/use-cache-nextjs|`'use cache'`]], que cacheia qualquer coisa: função, componente, página ou arquivo. Para o autor, é a primeira atualização do Next em muito tempo que ele olha "de uma maneira motivadora".

**A demo:** uma rota `/api/current-time` simula um backend externo. Na página, `getCurrentTime()` roda dentro de um server component assíncrono. Com `cacheComponents` ligado, o Next avisa que há dado não cacheado sem Suspense. A solução é isolar o componente que espera o dado num `<Suspense fallback>`, e a sidebar aparece na hora.

**As peças, em ordem:**
1. `'use cache'`: 15 min por padrão.
2. `cacheLife('seconds' | 'minutes' | 'hours' | 'days' | 'weeks' | 'max')`.
3. `cacheTag('current-time', ...)`.
4. `revalidateTag(tag, 'max')` numa Server Action: invalida, e o dado novo aparece no próximo acesso.
5. `updateTag(tag)`: invalida e já devolve a UI atualizada na resposta da própria action.
6. `'use cache: private'`: permite ler `cookies()`/`headers()`, e o Next reexecuta sozinho quando a action altera o cookie.

**O fechamento:** as diretivas (`use client`, `use server`) são do React, não do Next, e o autor diz que não há "para onde correr". Falta uma DevTools que mostre o que está cacheado. Vercel Workflows (`'use workflow'`) fica prometido para um próximo vídeo.

## Key Claims

**Claim:** No Next ≤ 15, cachear algo que não fosse o `fetch` nativo (Axios, chamada direta ao banco, SDK) exigia `unstable_cache`. Cachear o `fetch` exigia a opção `next: { revalidate, tags }`, uma extensão da API nativa que "a comunidade não gostou". No 16, `'use cache'` substitui as duas.
**Evidence:** Demo com `next: { revalidate: 1 }` e depois `3`: F5 seguidos só atualizam no intervalo. A documentação marca `unstable_cache` como "vai ser substituída".
**Confidence:** alta. `[skill: tech-mentor-frontend]` Cache Components troca o cache implícito por opt-in explícito: o código é dinâmico por padrão e você marca o que é cacheável. A flag é `cacheComponents: true` no `next.config.ts`, que completa o PPR e remove `experimental.ppr`/`dynamicIO`.

**Claim:** Com Cache Components, um dado lento e não cacheado sem Suspense trava a página inteira. O Next mostra um erro (o "negócio vermelho") pedindo uma suspense boundary. Isolar o trecho que faz `await` num componente próprio e envolvê-lo em `<Suspense fallback="Carregando">` deixa o resto da página (a sidebar) renderizar na hora.
**Evidence:** `setTimeout` de 2 s via `node:timers/promises`. Sem Suspense, nada aparece por 2 s. Com Suspense, a sidebar aparece e o fallback fica no lugar do dado. Ele observa que só mover o `await` para outro componente "não resolve nada": o que resolve é a boundary.
**Confidence:** alta. É o modelo de PPR: shell estático com buracos dinâmicos em streaming. Ver [[wiki/concepts/renderizacao-ssr-vs-csr]] e [[wiki/concepts/hydration]].

**Claim:** `'use cache'` sem configuração cacheia por 15 minutos. `cacheLife` (de `next/cache`) muda o perfil: `default`, `seconds`, `minutes`, `hours`, `days`, `weeks`, `max`. A documentação sugere segundos para preço e placar, minutos para feed, comentários e notícias, e horas para estoque, previsão do tempo e post de blog.
**Evidence:** Demo com `cacheLife('seconds')`: a data muda a cada segundo, por mais F5 que ele dê.
**Confidence:** alta para os perfis ([skill], [[wiki/concepts/ttl]]). Os exemplos por perfil vêm da própria documentação.

**Claim:** Até um cache de 1 segundo vale a pena: se 1 milhão de pessoas abre a mesma página de produto no mesmo segundo, "vão bater no backend uma única vez".
**Evidence:** Argumento verbal (e-commerce), sem medição.
**Confidence:** média. A direção está certa: microcache absorve picos ([[wiki/concepts/cache]], [[wiki/concepts/tolerancia-a-desatualizacao-de-cache]]). "Uma única vez" exige que as requisições concorrentes de um miss sejam deduplicadas. Sem isso, a expiração a cada segundo é justamente o gatilho de [[wiki/concepts/cache-stampede]]/[[wiki/concepts/thundering-herd]]. Além disso, em self-host com várias réplicas, cada instância tem o próprio cache em memória, a menos que se configure um `cacheHandler` compartilhado `[skill: tech-mentor-frontend]`. Se o Next deduplica o miss não foi verificado nesta sessão.

**Claim:** `'use cache'` funciona em função, componente, página e arquivo inteiro. Se a função vem de uma lib que você não controla, você coloca a diretiva no componente que a chama, ou na página.
**Evidence:** A diretiva foi movida da função para o componente: "tudo passa a funcionar igual".
**Confidence:** alta. `[skill: tech-mentor-frontend]` O compilador gera a chave a partir dos argumentos serializáveis e das variáveis capturadas.

**Claim:** Tag de cache deve nomear a *ação* do usuário que invalida o dado, não o *recurso* buscado ("muita gente faz cagada nessas tags").
**Evidence:** Remete a um vídeo anterior sobre cache no Next, ainda fora da wiki. Na demo, porém, a tag usada é `current-time`, isto é, o nome do recurso.
**Confidence:** baixa a média. É uma opinião sem argumento no vídeo, e a demo e a documentação nomeiam por recurso (`product-${id}`). Fica como questão aberta em [[wiki/concepts/cache-invalidation]].

**Claim:** `revalidateTag(tag, profile)` numa Server Action "apaga do cache", e "a próxima vez que o próximo usuário requisitar ela vai carregar de novo". O usuário que clicou não vê a mudança sem F5. O segundo argumento é um perfil, e `'max'` é o recomendado.
**Evidence:** Clicar não muda a tela. F5 mostra a data nova. Com `setTimeout` de 1 s, a aba nova "demorou um segundo".
**Confidence:** média. O fato observado bate, mas a explicação é imprecisa. `[external]` A documentação diz que `revalidateTag(tag, 'max')` tem semântica de [[wiki/concepts/stale-while-revalidate]]: o próximo acesso ainda recebe o conteúdo stale enquanto a revalidação roda em segundo plano. Para bloquear no dado fresco, a documentação indica `{ expire: 0 }`. A forma de 1 argumento está deprecada ([revalidateTag](https://nextjs.org/docs/app/api-reference/functions/revalidateTag); [upgrade v16](https://nextjs.org/docs/app/guides/upgrading/version-16)). A demo, que mostrou o dado novo no F5 e esperou 1 s, foi provavelmente em modo dev, onde o comportamento pode diferir (inferência).

**Claim:** `updateTag(tag)` é novo. Ele "faz o que o revalidate fazia nas versões anteriores": invalida e mostra o dado atualizado na hora para quem disparou a ação, sem F5. O caso de uso é trocar o avatar e vê-lo já atualizado no header, ao contrário do Google e do GitHub, que exigem "mais uns 4 F5".
**Evidence:** Clique → a data muda na mesma tela. Na aba Network, a Server Action é um POST para a própria página, e a resposta traz em streaming o payload RSC com a árvore atualizada.
**Confidence:** alta. `[external]` É a semântica de *read-your-writes*, e o `updateTag` só pode ser chamado dentro de Server Actions, não em Route Handlers ([updateTag](https://nextjs.org/docs/app/api-reference/functions/updateTag)). Já o `revalidateTag` com `'max'` não traz render novo na resposta da action ([Server Actions](https://nextjs.org/docs/app/guides/server-actions)). "Toda server action é uma requisição HTTP" está correto.

**Claim:** Cache por usuário sempre foi o ponto fraco do front: com 1 milhão de usuários, são 1 milhão de entradas por tipo de dado. Por isso, `cookies()`/`headers()` dentro de `'use cache'` dá erro. `'use cache: private'` libera a leitura, e uma Server Action que faz `cookieStore.set(...)` faz o Next reexecutar a função dependente e atualizar a tela "automaticamente".
**Evidence:** Demo com `getUserCookies` e `<Suspense>`. Editar o cookie na aba Application aparece no F5. O botão "Atualizar cookies" muda a tela na hora.
**Confidence:** alta para o comportamento. `[external]` Os resultados de `'use cache: private'` ficam só no navegador: em produção não são guardados no cache do servidor, não aceitam `cacheHandler` customizado e saem do shell estático ([use cache: private](https://nextjs.org/docs/app/api-reference/directives/use-cache-private)). Isso bate com a frase dele sobre "coisas que vivem apenas no navegador". `[skill: tech-mentor-frontend]` A alternativa em `'use cache'` comum é ler o cookie fora e passar o valor como argumento, porque ele entra na chave do cache. Ver [[wiki/concepts/sessoes-http-cookies]].

**Claim:** Diretivas como `use client` e `use server` são do React, não do Next, e outros frameworks (Astro) caminham na mesma direção. "Não tem mais para onde correr" para quem quer continuar no React.
**Evidence:** Afirmação do autor.
**Confidence:** média-alta. `use client`/`use server` estão na especificação do React (RSC). Já `'use cache'` e `'use workflow'` são diretivas da Vercel e do Next, não do React. O vídeo junta as duas coisas. Ver [[wiki/entities/react]].

**Claim:** A Vercel lançou Workflows (`'use workflow'`), uma alternativa a Trigger.dev e Inngest para jobs longos em background, linha que a Cloudflare também segue.
**Evidence:** Só a página do produto aparece na tela. O vídeo sobre Workflows fica prometido.
**Confidence:** média: é um anúncio, sem demo. Ver [[wiki/concepts/filas-e-workers]] e [[wiki/entities/vercel]].

## O que o vídeo não mostra

- **Segurança de dados por usuário:** `'use cache'` comum numa função que devolve dado do usuário, sem o usuário na chave, vaza dado entre contas. O vídeo só mostra o caminho seguro (o erro, e depois `private`).
- **Self-host:** cache em memória por instância e `cacheHandler` compartilhado (Redis) para várias réplicas não aparecem.
- **Visibilidade:** o próprio autor diz que falta uma DevTools mostrando o que está cacheado e por quanto tempo.

## Detalhes de ferramenta (contexto)

- Zed: profiles em settings ("dev" com fonte pequena, "record" com fonte grande para gravar).
- Pattern favorito do autor: o client component (botão com `onClick`) recebe por props uma Server Action definida no server component pai, com `'use server'` dentro da função.

## Entities & Concepts Touched

- [[wiki/entities/nextjs]] (novo)
- [[wiki/concepts/use-cache-nextjs]] (novo)
- [[wiki/entities/diego-fernandes]]: autor.
- [[wiki/entities/rocketseat]]: canal.
- [[wiki/entities/react]]: diretivas e Suspense.
- [[wiki/entities/vercel]]: Next.js e Workflows.
- [[wiki/concepts/cache]]
- [[wiki/concepts/cache-invalidation]]
- [[wiki/concepts/stale-while-revalidate]]
- [[wiki/concepts/ttl]]
- [[wiki/concepts/cache-stampede]]
- [[wiki/concepts/thundering-herd]]
- [[wiki/concepts/tolerancia-a-desatualizacao-de-cache]]
- [[wiki/concepts/renderizacao-ssr-vs-csr]]
- [[wiki/concepts/hydration]]
- [[wiki/concepts/sessoes-http-cookies]]
- [[wiki/concepts/filas-e-workers]]

## Open Questions

- **Tags por ação ou por recurso:** a tese dele contradiz a própria demo e a documentação. O vídeo anterior, que traria o argumento, não está na wiki.
- **`revalidateTag` + `'max'` em dev × prod:** a demo bloqueou no dado novo, e a documentação diz stale-while-revalidate. Falta confirmar em produção.
- **Deduplicação de miss:** "1 milhão de pessoas, uma única ida ao backend" depende do Next coalescer misses concorrentes. Não verificado.
- **Trechos literais da transcrição:** "eu não quero h incarem" e "com Node, com B" (Bun?).

## Raw Quotes

> "Fazia bastante tempo que eu não olhava para alguma atualização do Next de uma maneira motivadora."

> "Dentro daquele segundo, essas 1 milhão de pessoas vão bater no backend uma única vez."
