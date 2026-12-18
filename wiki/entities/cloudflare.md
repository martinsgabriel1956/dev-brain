---
type: entity
title: "Cloudflare"
aliases: ["cloudflare"]
date_created: 2026-09-29
date_updated: 2026-12-17
source_count: 5
tags: [organizacao, cdn, seguranca, bot-detection]
skill: tech-mentor-security
status: stub
---

# Cloudflare

Empresa de CDN/segurança que lançou o [[wiki/concepts/cloudflare-turnstile]] em 2022 ([[wiki/concepts/proof-of-work]] + [[wiki/concepts/proof-of-space]]). Ver também [[wiki/concepts/bot-detection]].

## Rate Limit no Cloudflare

Permite regras de rate limit por características da requisição (caminho da URL, país etc.) com bloqueio/mitigação na borda, antes de chegar à aplicação. Ver [[wiki/concepts/rate-limit-camadas-de-posicionamento]].

## CDN na frente do próprio site

Em [[wiki/sources/frontpush-cache-e-cdn-css-js-inline-incorporado-externo]], o "CDN ou arquivo local" é tratado como escolha entre o seu servidor em São Paulo e uma CDN de bibliotecas. Com o site atrás da Cloudflare (ou Vercel, Netlify), o arquivo local também sai do ponto de presença mais próximo.

## Cloudflare Pages Como Opção de Deploy

Em [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]], [[wiki/entities/augusto-galego]] cita Cloudflare R2 e Pages ("eu nunca usei") como alternativa ao S3 para servir o front-end estático do encurtador.

## Robôs identificados e cobrados

Web Bot Auth identifica o operador de um robô por assinatura; Pay Per Crawl cobra por requisição com [[wiki/concepts/http-402-payment-required|HTTP 402]] (*closed beta*) `[external]` ([docs](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/)). Citados em [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]].

## Key sources

- [[wiki/sources/historia-do-captcha-do-teste-de-turing-ao-turnstile]]
- [[wiki/sources/rate-limit-arquitetura-onde-aplicar-estado-compartilhado-bernardo-lobato]] — regras de rate limit na borda
- [[wiki/sources/frontpush-cache-e-cdn-css-js-inline-incorporado-externo]]: FrontPUSH, otimização aula 02: CDN na frente do site
- [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]: Pages como opção para front-end estático
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: identificação de agentes e Pay Per Crawl
