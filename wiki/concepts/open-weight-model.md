---
type: concept
title: "Modelo Open Weight"
aliases: ["open weight","pesos abertos"]
date_created: 2026-09-30
date_updated: 2026-12-14
source_count: 3
tags: [tech-mentor-ai, open-weight, llm, inferencia]
skill: tech-mentor-ai
status: stub
---

# Modelo Open Weight

Modelo cujos pesos podem ser baixados; quem tem infraestrutura pode hospedá-lo e vendê-lo como serviço. Contraste com *closed weight* (OpenAI, Anthropic), em que a empresa dona define o preço e não divulga o modelo. Consequência central em [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]]: o **preço deixa de ser central e passa a ser distribuído** — cada provedor define o seu, e a escolha na [[wiki/entities/openrouter]] é modelo + provedor. Exemplo: [[wiki/entities/deepseek]].

Nota: "open weight" não implica licença permissiva nem código de treino aberto; licenças variam (Apache 2.0, licenças comunitárias) [skill: tech-mentor-ai, `references/ai/open-weight-deployment-2026.md`].

Relacionados: [[wiki/concepts/quantizacao-de-llm]], [[wiki/concepts/pool-de-provedores-llm]], [[wiki/concepts/corrida-preco-qualidade-llm]].

## Llama Chamado de "Código Aberto"

Erro comum em divulgação ([[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]): chamar o Llama de "código aberto". `[skill: tech-mentor-ai]` A licença Llama 4 Community é gratuita até 700M usuários ativos mensais, exige acordo acima disso e a marca "Built with Llama". Para uso irrestrito, a referência indica modelos Apache 2.0 (Gemma 4, Qwen3.5). DeepSeek V3.2 sai sob MIT.

## "Open source" que é pesos abertos

[[wiki/sources/como-uma-llm-funciona-por-dentro]] chama DeepSeek e MiniMax de "open source", mas descreve o que é pesos abertos: "os pesos são públicos", dá para rodar local, sem API, sem pagar por token, sem mandar dados para ninguém, e ajustar ao próprio caso. O DeepSeek R1 sai sob licença MIT (uso comercial livre), mas sem dados nem código completo de treino. Contraste do vídeo: GPT, Claude e Gemini só pela empresa ou terceiros (AWS, Azure).

## Key sources

- [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]]
- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: Llama chamado de "código aberto"; licença comunitária, não OSI
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: DeepSeek e MiniMax chamados de "open source"; vantagens de rodar local
