---
type: concept
title: "HTTP 402 Payment Required"
aliases: ["402", "payment required", "status 402"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [http, status-code, pagamentos, agentes-ia, crawler]
skill: tech-mentor-ai
status: draft
---

# HTTP 402 Payment Required

[[wiki/concepts/http-status-code|Status]] que diz "este recurso é pago". Na norma continua sem semântica definida: "reserved for future use" ([RFC 9110, 15.5.3](https://www.rfc-editor.org/rfc/rfc9110.html#name-402-payment-required)) `[external]`. Na prática, voltou a ser usado para cobrar de máquinas [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]].

## O padrão comum

1. O cliente pede o recurso.
2. O servidor responde 402 com o preço e as condições.
3. O cliente repete o pedido com a prova ou a intenção de pagamento.
4. O servidor devolve 200 com o conteúdo.

Funciona bem para software porque o preço chega dentro do protocolo, sem página de checkout.

## Quem usa `[external]`

| Uso | Como | Situação |
|---|---|---|
| Pay Per Crawl ([[wiki/entities/cloudflare]]) | 402 com `crawler-price`; o robô repete com `crawler-exact-price`, ou já manda `crawler-max-price`. Preço fixo por requisição, por domínio | *Closed beta* ([docs](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/), [blog](https://blog.cloudflare.com/introducing-pay-per-crawl/)) |
| Machine Payments Protocol ([[wiki/entities/stripe]] e Tempo) | 402 com requisitos; nova tentativa com credencial; resposta com recibo. Cartão (token) ou stablecoin | Protocolo aberto ([docs](https://docs.stripe.com/payments/machine/mpp)) |
| x402 (origem na Coinbase) | Pagamento em stablecoin por requisição | [skill: tech-mentor-ai]; volume ainda baixo, marcado "verificar" |

Os três usam o mesmo código com cabeçalhos e provas diferentes. Responder 402 não basta para ser compatível com algum deles.

## Cuidados

- O cliente precisa de teto de gasto antes de repetir a chamada sozinho ([[wiki/concepts/pagamento-por-agente]]).
- Repetição após timeout pode cobrar duas vezes ([[wiki/concepts/idempotencia]]).
- Não confundir com 403 (sem permissão) nem com [[wiki/concepts/http-429-too-many-requests|429]] (limite de taxa).

## Key Sources

- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] — o 402 como exemplo de web que passa a atender máquinas
