---
type: entity
title: "Shopify"
aliases: ["shopify inc"]
date_created: 2026-07-07
date_updated: 2026-12-17
source_count: 5
tags: [e-commerce, mysql, redis, skip-locked, escala, grande-rollback, claude-code, agents-md, agentes-ia]
skill: tech-mentor-backend
status: stub
---

# Shopify

Plataforma de e-commerce que hospeda ~14% das lojas online americanas. Em 2025, redesenhou seu sistema de reserva de estoque, saindo de uma arquitetura híbrida [[wiki/concepts/redis]] + [[wiki/concepts/mysql]] para um modelo 100% MySQL usando [[wiki/concepts/skip-locked]], onde cada unidade de estoque é uma linha física na tabela em vez de um contador numa coluna.

## Escala Citada

Na Black Friday de 2025, a Shopify processou vendas na ordem de **US$ 5,1 milhões por minuto**. O redesenho de estoque reduziu leituras em 50% e transações em 33%, mantendo a CPU do banco abaixo de 50% nos picos.

## CEO Técnico e Adoção Agressiva de Agentes de IA

Segundo [[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]], a Shopify foi uma das primeiras empresas a adotar agentes de IA pesadamente dentro da operação, com contrato firmado com a [[wiki/entities/openai]] antes da adoção em massa de agentes em outras corporações. Seu CEO, [[wiki/entities/tobi-lutke|Tobi Lütke]], é citado como exemplo de fundador com background técnico forte que faz *commits* diretos em produção — contraponto ao risco de CEOs não técnicos fazendo o mesmo (ver [[wiki/concepts/everyone-ships]]).

## Controvérsia AGENTS.md vs. CLAUDE.md

Tobi Lütke declarou publicamente estar considerando banir o [[wiki/entities/claude-code|Claude Code]] dentro da Shopify até a [[wiki/entities/anthropic]] passar a suportar o formato compartilhado `AGENTS.md`. Ver detalhamento e nota de verificação em [[wiki/concepts/agents-md-vs-claude-md]].

## Ver Também

- [[wiki/concepts/grande-rollback]] — a Shopify como um dos casos citados dessa tendência
- [[wiki/entities/37signals]] — referenciada como precedente/inspiração no artigo técnico da Shopify
- [[wiki/concepts/agents-md-vs-claude-md]] — controvérsia pública sobre configuração de agentes

## Monolito modular (2017-2019)

Segundo [[wiki/sources/desconstruindo-o-monolito-shopify]] ([[wiki/entities/kirsten-westeinde]], 2019), o codebase central é um dos maiores em Rails do mundo (mais de dez anos, mais de mil devs). Em 2016 o monolito ficou frágil e difícil de aprender; a empresa recusou microsserviços e lançou o projeto Componentization: reorganização por domínio num PR big bang (~6.000 classes rotuladas numa planilha), API pública e posse de dados por componente, e o [[wiki/entities/wedge-shopify|Wedge]] para medir violações. Resultado citado: troca do motor de impostos legado.

**Correção:** a nota da Kiper Academy abaixo ("migrou de monolito para microsserviços") contradiz a fonte primária, que descreve monolito → monolito modular.

## Comércio por agentes

Oferece servidor MCP e catálogo para agentes buscarem produtos, montarem carrinho e iniciarem checkout; o comprador ainda confirma o total ou paga na página da loja `[external]` ([docs](https://shopify.dev/docs/agents)). Citado em [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]].

## Key Sources

- [[wiki/sources/shopify-redis-para-mysql-skip-locked-black-friday]]
- [[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]] — CEO técnico shipando código, contrato antecipado com OpenAI, controvérsia AGENTS.md

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — citada como caso de transição de monolito para microsserviços (relato do áudio, não verificado).
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — monolito modular, Componentization, Wedge; fonte primária
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: agentes descobrindo produtos e passando pelo checkout
