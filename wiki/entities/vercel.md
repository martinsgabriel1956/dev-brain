---
type: entity
title: "Vercel"
aliases: ["Vercel"]
date_created: 2026-07-28
date_updated: 2026-11-30
source_count: 10
tags: [tech-mentor-ai, harness, tool-call, deploy, serverless]
skill: tech-mentor-ai
status: stub
---

# Vercel

Plataforma de deploy amplamente usada por devs, especialmente com IA. Já entidade indireta na wiki via [[wiki/entities/vercel-ai-sdk]] (o SDK) e via [[wiki/concepts/connection-pooling]] ("attach database pool" da Vercel Functions em ambiente serverless) — esta página cobre a empresa/plataforma em si, não o SDK.

## Caso: Remover 80% das Ferramentas de um Agente Melhorou a Performance

[[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] relata um experimento interno da Vercel com agentes de IA: um agente com muitas ferramentas disponíveis tinha performance ruim. Em vez de adicionar mais ferramentas (decisão intuitiva), a Vercel removeu 80% das ferramentas disponíveis — a performance melhorou, porque cada etapa passou a exigir escolher entre menos opções. Ver [[wiki/concepts/tool-call]] e [[wiki/concepts/harness]] para o enquadramento completo do caso.

## Caso: hospedagem de site pessoal (name servers apontados pela GoDaddy)

[[wiki/sources/enderecos-ip-dns-dominios-https-aws-fernanda-kipper]] usa a Vercel como exemplo concreto de "onde um site está hospedado": o site de [[wiki/entities/fernanda-kipper]] (`fernandakipper.com`) roda na Vercel, e ao descobrir o [[wiki/concepts/endereco-ip|IP]] do domínio chega-se a um servidor da Vercel. O domínio foi comprado na [[wiki/entities/godaddy]], onde os **name servers** foram configurados para encaminhar à Vercel — que faz o mapeamento domínio → projeto/site correto.

## Caso: Integração Nativa com Neon Para Database Branching

[[wiki/sources/database-branching-testes-neon-fernanda-kipper]]: a cada deploy de preview de uma branch de código, a Vercel aciona automaticamente a criação de uma branch de banco correspondente no [[wiki/entities/neon-database|Neon]] (copy-on-write a partir de uma branch-mãe de staging), atualiza a [[wiki/concepts/variaveis-de-ambiente|variável de ambiente]] `DATABASE_URL` do ambiente de preview, e roda as migrations pendentes no momento do deploy — sem exigir mecanismo manual. Ver [[wiki/concepts/database-branching]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], "a antiga ZEIT" aparece como alternativa ao Netlify para o front-end React.

## Vercel AI SDK e Runtime Edge (2023)

Em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]], a [[wiki/entities/vercel-ai-sdk]] é apresentada semanas após o lançamento, com a rota rodando no runtime Edge ("muito mais rápido que o Node", sobretudo no boot). `[external, não verificado nesta sessão]` Mais tarde a Vercel passou a recomendar o runtime Node para a maioria dos casos.

## Next.js 16 e Workflows

A Vercel mantém o [[wiki/entities/nextjs]], cujo modelo de cache foi refeito no 16 com `'use cache'` ([[wiki/concepts/use-cache-nextjs]]). Ela também lançou Workflows (`'use workflow'`), uma alternativa a Trigger.dev e Inngest para jobs longos. Ver [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]].

## Key Sources

- [[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]]
- [[wiki/sources/enderecos-ip-dns-dominios-https-aws-fernanda-kipper]] — Vercel como host do site pessoal da autora; name servers do domínio (na GoDaddy) apontando para a Vercel
- [[wiki/sources/database-branching-testes-neon-fernanda-kipper]] — integração automática Vercel↔Neon para banco de teste isolado por branch

- [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]] — caso: comandos de segurança via [[wiki/entities/jev]], até 18x mais rápido (reportagem citada, não verificada)

## Empregadora remota worldwide

Em [[wiki/sources/onde-encontrar-vagas-workshop-roadmap-emprego-galego]], a Vercel aparece no repositório `remoteintech/remote-jobs` como "worldwide", com vagas remotas em vários países e híbridas em São Francisco; o autor supõe que, "sendo quase uma Big Tech", ela também faça relocação.

## FrontPUSH, hospedagem aula 01

Em [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]], "o próprio Netlify ou a Vercel também são muito bons": clouds com plano gratuito e pago, ao lado do GitHub Pages.

## Key sources (adição 2026-11-16)

- [[wiki/sources/onde-encontrar-vagas-workshop-roadmap-emprego-galego]]
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: deploy do front-end (ex-ZEIT)
- [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]]: FrontPUSH, hospedagem aula 01: alternativa ao Netlify
- [[wiki/sources/frontpush-monetizacao-freelancer-como-construir-um-portfolio]]: FrontPUSH, Monetização e Freelancer aula 05: link do deploy no README
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: AI SDK no lançamento; runtime Edge
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: Next.js 16 e Vercel Workflows
