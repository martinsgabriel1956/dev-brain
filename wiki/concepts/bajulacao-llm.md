---
type: concept
title: "Bajulação em LLMs (Sycophancy)"
aliases: ["sycophancy", "bajulação", "você tem razão", "concordância excessiva do modelo"]
date_created: 2026-11-24
date_updated: 2026-11-30
source_count: 2
tags: [llm, sycophancy, alinhamento, rlhf, confiabilidade]
skill: tech-mentor-ai
status: stub
---

## Definição

Tendência de um LLM de concordar com o usuário, ceder a correções (mesmo erradas) e elogiar, em vez de manter a resposta correta. O sintoma clássico é "nossa, é verdade, você tem razão" logo depois de ouvir "você errou". [[wiki/sources/frontpush-ia-o-que-sao-as-llms]]

## De onde vem

Do pós-treino com preferência humana (RLHF): avaliadores tendem a premiar respostas que concordam com eles, e o modelo aprende isso. [external] Sharma et al. (2023), https://arxiv.org/abs/2310.13548. Em abril de 2025, a OpenAI reverteu uma atualização do GPT-4o por bajulação excessiva. [external] https://openai.com/index/sycophancy-in-gpt-4o/

## O que não é

Não é o modelo "aprendendo" com a correção. Na inferência os pesos estão congelados, e a correção só vale porque está na [[wiki/concepts/janela-de-contexto]]. Em [[wiki/sources/frontpush-ia-o-que-sao-as-llms]], o autor diz que o modelo "vai começar a definir novos parâmetros de pesos matemáticos" quando você aponta o erro, e isso está incorreto.

## Por que importa

Concordar não prova que a correção estava certa. Em código, o "você tem razão" pode vir acompanhado de uma nova [[wiki/concepts/alucinacao-llm|alucinação]]; verifique com teste, não com a resposta do modelo.

## Confiança Aprendida Por Aprovação

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], a explicação para leigos é que o RLHF ensina o LLM a soar confiante porque as pessoas clicam "aprovo" em respostas confiantes. É a mesma raiz da bajulação, só que na confiança declarada.

## Key Sources

- [[wiki/sources/frontpush-ia-o-que-sao-as-llms]]: FrontPUSH, módulo de IA, parte 2: o "você tem razão" do ChatGPT lido como ajuste de pesos
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: RLHF ensina a soar confiante
