---
type: concept
title: "Renderização SSR vs. CSR"
aliases: ["server-side rendering", "client-side rendering", "SSR", "CSR", "SSR vs CSR"]
date_created: 2026-09-14
date_updated: 2026-12-04
source_count: 15
tags: [frontend, ssr, csr, nodejs, event-loop, performance, nextjs]
skill: lang-dynamic
status: stable
---

# Renderização SSR vs. CSR

Duas formas de decidir **onde** o HTML de uma página é montado — e, por consequência, **quem paga o custo computacional** dessa montagem.

## Client-Side Rendering (CSR)

O navegador baixa JavaScript, HTML e CSS, e é o próprio navegador quem monta a página. O servidor só entrega arquivos estáticos e responde chamadas de API — ele não participa da renderização em si. Quem executa o trabalho de montar o DOM é o **cliente**.

## Server-Side Rendering (SSR)

O servidor roda o componente, monta o HTML completo e devolve a página já pronta para o navegador. É o modelo do Next.js, do Remix, e de server components. Aqui, quem paga o custo de CPU da renderização é o **servidor** — não o cliente.

## Por que essa escolha importa além de performance percebida

A escolha entre SSR e CSR não é só sobre First Contentful Paint ou SEO — ela decide **onde o custo de CPU da renderização recai**. Em Node.js, isso tem uma implicação estrutural: o runtime é [[wiki/concepts/thread|single thread]] no [[wiki/concepts/event-loop-performance-js|event loop]], e renderização SSR complexa é uma operação **CPU-bound** (ao lado de criptografia, compactação, parsing de payloads grandes), diferente da maioria do trabalho de servidor, que é **I/O-bound** (disco, rede, banco) e pode ser delegado sem travar a thread principal.

Uma renderização SSR pesada (componente gigante, transformação grande de dados antes de renderizar) segura a thread principal do Node.js inteira: nenhuma outra requisição é processada enquanto ela roda — nem mesmo callbacks de I/O que já retornaram. O efeito visível para o usuário é a página carregando e nunca renderizando (tela em branco), e o efeito agrava com mais tráfego simultâneo na mesma rota.

## Mitigações para o custo de CPU do SSR

- **Cache de renderização** — evitar regenerar o mesmo HTML para requisições repetidas da mesma página; ver [[wiki/concepts/cache]] e ISR (Incremental Static Regeneration) do Next.js como estratégia híbrida entre estático e dinâmico.
- **Streaming SSR / renderização incremental** — técnicas mais recentes (fora do escopo da fonte que originou esta página) que enviam HTML em pedaços conforme fica pronto, em vez de bloquear até o componente inteiro terminar.
- **Worker threads** — deslocar o trabalho CPU-bound da renderização para uma thread separada quando o volume justificar; ver [[wiki/concepts/thread]].
- **Filas** — em casos extremos (ex. geração de relatório/PDF via SSR sob demanda), tirar o trabalho pesado do caminho síncrono da requisição; ver [[wiki/concepts/filas-e-workers]].

## Depois do SSR: hydration

No CSR puro não há esse passo; no SSR, depois que o HTML chega pronto, o JavaScript do cliente ainda precisa "acordar" a página para torná-la interativa — ver [[wiki/concepts/hydration]].

## Ver também

- [[wiki/concepts/event-loop-performance-js]] — por que operações síncronas pesadas bloqueiam tudo em Node.js
- [[wiki/concepts/thread]] — worker threads como via de escape para trabalho CPU-bound
- [[wiki/concepts/cache]] — como evitar recomputar o mesmo HTML repetidamente
- [[wiki/concepts/hydration]] — o que acontece depois que o HTML do SSR chega ao navegador

## Na NLW #1, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] monta renderização no servidor com o [[wiki/entities/nunjucks]]: `res.render` passa o HTML "pelo motor" e devolve "o HTML puro" com os dados do servidor. Chama a arquitetura de "full MVC" e "full stack". Ver [[wiki/concepts/template-engine]].

A NLW #1 traz o mesmo produto, o Ecoleta, nos dois modelos. Na trilha de [[wiki/entities/mayk-brito]], o HTML é renderizado no servidor com Nunjucks ([[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]]). Na de [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]), uma API JSON é consumida por um SPA em React e por um app React Native.

Demonstração de CSR em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: a página do Ecoleta vem vazia (só `div#root`) e o JavaScript monta tudo depois. É o contraponto direto ao SSR com Nunjucks da trilha de Mayk.

O Ecoleta nos dois modelos, lado a lado: [[wiki/questions/nlw-1-duas-trilhas-ecoleta-comparacao]].

O Proffy nos dois modelos (formulário com POST e Nunjucks x estado do React com `api.post`): [[wiki/questions/nlw-2-duas-trilhas-proffy-comparacao]].

Em [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]], a "dinamicidade" do e-commerce é atribuída ao JavaScript, mas cada produto numa página própria também sai do servidor (SSR), o caminho comum em lojas por causa de SEO.

Em [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]], a demo é CSR em miniatura: página vazia, JavaScript cria o link e o anexa a `div#app`. A frase "o JavaScript sozinho constrói a página" só vale para esse modo.

## Shell Estático e Buracos Dinâmicos (Next 16)

Com Cache Components, o dado lento fica num `<Suspense>`: a sidebar sai na hora e o resto chega em streaming. Sem a boundary, o Next acusa erro. Ver [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]].

## Key Sources

- [[wiki/sources/node-single-thread-ssr-bloqueio-event-loop]]
- [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]]: SSR com Nunjucks; "full MVC"

## Na NLW #2, dia 1 (Diego Fernandes)

De novo a `div#root` vazia: o React "vai rodar sempre a partir do lado do cliente", e com JavaScript desabilitado "não vai ter nada". Antes, no MVC, "o HTML [...] já vinha pronto lá do servidor". Ver [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]].

## Key sources (adição 2026-10-14)
- [[wiki/sources/historia-do-front-end-akita-ep4]] — origem histórica: templates no servidor (PHP/ASP) vs. SPAs que movem o estado ao cliente
- [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]: o Ecoleta em CSR (API + React) x a versão SSR com Nunjucks
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: Ecoleta web em CSR (div#root vazia)
- [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]]: NLW #2, Diego, dia 1: div#root e MVC × SPA
- [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]]: FrontPUSH, JavaScript aula 01: dinâmico no servidor × no navegador
- [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]]: FrontPUSH, JavaScript aula 09: CSR em miniatura
- [[wiki/sources/frontpush-conceitos-gerais-react-interface-dinamica-spa-virtual-dom-jsx]]: FrontPUSH, React aula 03: a KaBuM recarrega a página: exemplo de servidor, não de SPA
- [[wiki/sources/frontpush-spa-metodos-tradicional-vs-spa-json-api-multiplos-clientes]]: FrontPUSH, React aula 04: "método tradicional" (servidor monta HTML, ~50 KB) × "método SPA" (JSON, ~5 KB)
- [[wiki/sources/frontpush-spa-componentes-estrutura-app-js-componentizacao]]: FrontPUSH, React aula 05: produto 10 × produto 12: "computacionalmente [...] bem mais barato" mandar só a informação
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: auth em CSR (cookie via browser) × SSR (repassar headers com `next/headers`)
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: Suspense obrigatório para dado não cacheado (PPR)

## No React: The Complete Guide (Maximilian Schwarzmüller)

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] (2017) define o React pelo cliente: apps React "não rodam no servidor, eles rodam no navegador" ([[wiki/sources/react-the-complete-guide-02-o-que-e-react]]), e a SPA como o modelo mais popular ([[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]). Desatualizado: SSR e Server Components são parte do React hoje.

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-02-o-que-e-react]]
- [[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]
