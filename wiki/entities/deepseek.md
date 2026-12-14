---
type: entity
title: "DeepSeek"
aliases: ["Deep Seek", "DeepSeek AI"]
date_created: 2026-07-21
date_updated: 2026-12-14
source_count: 7
tags: [deepseek, china, llm, open-source, organização, prompt-caching]
skill: tech-mentor-ai
status: stub
---

# DeepSeek

Lab de IA chinês, criador de modelos open source considerados referência de custo-benefício no mercado. Citado em [[wiki/sources/kimi-k3-china-mercado-ia-open-source]] como detentor do **DeepSeek V4 Pro** — até o lançamento do [[wiki/entities/moonshot-ai|Kimi K3]], o maior modelo open source disponível, com bom preço e qualidade real.

## Modelos citados

- **DeepSeek V4 Pro** — modelo maior, recomendado para tarefas que exigem mais capacidade
- **DeepSeek Flash V4** — citado como exemplo de modelo adequado para tarefas do dia a dia (chat, pergunta-resposta), em contraste com modelos de grande porte desenhados para tarefas agentic longas (ver [[wiki/concepts/modelo-frontier]])

## Custo por Tarefa vs. Modelos Frontier

[[wiki/sources/gestao-de-custo-velocidade-modelos-de-ia-fable-sol]] cita o DeepSeek V4 pontuando 44 no coding index do [[wiki/entities/artificial-analysis|Artificial Analysis]] (vs. 59-60 do Fable/Sol) a um custo por tarefa estimado em ~1/70 do custo do Fable ([[wiki/entities/anthropic]]) — o dado quantitativo central usado para ilustrar a corrida preço/qualidade em [[wiki/concepts/corrida-preco-qualidade-llm]].

## DeepSeek Harness

Lançamento relatado: [[wiki/entities/deepseek-harness]], harness open source "everything is a plugin" (não verificado).

## Raciocínio, Programação e Eficiência (Divulgação)

Em [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]], o DeepSeek aparece como competitivo em desafios de programação e raciocínio passo a passo, com "alto desempenho sem exigir recursos computacionais massivos". O vídeo não menciona que os pesos são abertos nem a arquitetura [[wiki/concepts/mixture-of-experts|MoE]], que é de onde vem a eficiência.

## DeepSeek R1, V3.1 e V3.2

Em [[wiki/sources/como-uma-llm-funciona-por-dentro]]: o **R1** (janeiro de 2025) viralizou e chamou atenção para os modelos abertos da China; MoE com 671B parâmetros totais e 37B ativos; treino "bem mais barato" que o dos americanos; licença MIT. O vídeo diz que superou GPT e Claude em matemática e programação competitiva; o paper compara com o OpenAI o1 em patamar parecido (https://arxiv.org/abs/2501.12948) `[external]`. O **V3.1** é híbrido (alterna raciocínio profundo e resposta direta) e o **V3.2** já está disponível. O custo de ~US$ 5,6M que circulou cobre só a última rodada de treino do V3 `[external]`.

## Key Sources

- [[wiki/sources/kimi-k3-china-mercado-ia-open-source]]
- [[wiki/sources/gestao-de-custo-velocidade-modelos-de-ia-fable-sol]] — DeepSeek V4 como referência de custo-benefício, ~70× mais barato por tarefa que o Fable
- [[wiki/sources/prompt-caching-kv-cache-engenharia-de-contexto-ronald-hulk]] — citado (via [[wiki/entities/openrouter]]) como exemplo de modelo que aceita [[wiki/concepts/prompt-caching]] com prompts pequenos, mínimo de tokens não verificado nesta ingestão
- [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]] — DeepSeek V4 Flash usado em clientes via OpenRouter; exemplo de modelo servido por vários provedores em FP4/FP8/16
- [[wiki/sources/harness-engineering-dicionario-do-programador-guias-sensores]] — DeepSeek Harness
- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: raciocínio, código e eficiência; pesos abertos omitidos
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: R1 (MoE 671B/37B, MIT), V3.1 híbrido, V3.2
