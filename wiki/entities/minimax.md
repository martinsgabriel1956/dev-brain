---
type: entity
title: "MiniMax"
aliases: ["Minimax", "MiniMax-01", "MiniMax M2.5"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [minimax, china, llm, open-weight, organizacao, long-context]
skill: tech-mentor-ai
status: stub
---

# MiniMax

Empresa chinesa de IA que publica modelos de pesos abertos ([[wiki/concepts/open-weight-model]]).

## Modelos citados

- **MiniMax-01:** introduziu a **Lightning Attention**, alternativa à atenção tradicional do Transformer ([[wiki/concepts/self-attention]]); 456 bilhões de parâmetros e contexto de 4 milhões de tokens, "20 a 30 vezes mais do que a maioria dos modelos" ([[wiki/sources/como-uma-llm-funciona-por-dentro]]). Pelo paper, é [[wiki/concepts/mixture-of-experts]] com 45,9B parâmetros ativos por token, e os 4M tokens valem na inferência (https://arxiv.org/abs/2501.08313) `[external]`.
- **MiniMax M2.5** (fevereiro de 2026, segundo o vídeo): "compete com Claude Opus 4.5 custando 20 vezes menos". **Não verificado**; afirmação de comparação de preço e qualidade, sem benchmark citado.

Lightning Attention é uma forma de atenção linear: troca o custo quadrático por linear, o que viabiliza o contexto enorme ([[wiki/concepts/janela-de-contexto]]). O que se perde em qualidade fica em aberto na fonte.

## Key Sources

- [[wiki/sources/como-uma-llm-funciona-por-dentro]] — MiniMax-01 (Lightning Attention, 456B, 4M tokens) e M2.5 como exemplos de modelo chinês de pesos abertos
