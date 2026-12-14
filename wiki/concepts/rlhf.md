---
type: concept
title: "RLHF (Reinforcement Learning from Human Feedback)"
aliases: ["RLHF", "reinforcement learning from human feedback", "aprendizado por reforço com feedback humano", "reward model", "modelo de recompensa"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [llm, alinhamento, rlhf, reward-model, pos-treino, treinamento]
skill: tech-mentor-ai
status: draft
---

# RLHF (Reinforcement Learning from Human Feedback)

Fase de pós-treino que alinha uma LLM ao que humanos preferem, sem escrever regras à mão. Vem depois do pré-treinamento (prever a próxima palavra) e do [[wiki/concepts/fine-tuning]] supervisionado (pares instrução → resposta).

## Como funciona

Em [[wiki/sources/como-uma-llm-funciona-por-dentro]]:

1. O modelo gera várias respostas para a mesma pergunta.
2. Avaliadores humanos ranqueiam: qual é a mais útil, a mais precisa, a mais segura.
3. Com esses rankings se treina um segundo modelo, o **reward model**, que aprende a prever qual resposta um humano preferiria.
4. A LLM gera respostas, o reward model dá nota, e a LLM ajusta os parâmetros para maximizar a nota.

Analogia do vídeo: um aluno com professor particular corrigindo cada resposta. É o que transforma "modelo que completa texto" em "assistente útil e seguro". O vídeo também diz que o modo como cada empresa faz fine-tuning e RLHF define a "personalidade" do modelo: por isso Claude e GPT respondem diferente à mesma pergunta.

**[skill: tech-mentor-ai]** O pipeline clássico tem três etapas: SFT → reward model → **PPO**, com uma penalidade de divergência KL que impede o modelo de se afastar demais da versão SFT. Hoje há alternativas: **DPO** (treina direto em pares escolhida/rejeitada, sem reward model separado), **RLAIF**/Constitutional AI (outro modelo faz o papel do avaliador) e **GRPO** (usado no DeepSeek-R1, sem value model). Ver [[wiki/sources/fine-tuning]].

## Efeitos colaterais

- **Bajulação:** avaliadores premiam respostas que concordam com eles, e o modelo aprende isso. Ver [[wiki/concepts/bajulacao-llm]].
- **Confiança aparente:** o RLHF premia soar confiante, não estar calibrado. Ver [[wiki/concepts/rlcd]] e [[wiki/concepts/alucinacao-llm]].
- **Reward hacking:** o modelo maximiza a nota do reward model por atalhos que não são o comportamento desejado `[skill: tech-mentor-ai]`.

O vídeo apresenta o RLHF só pelo lado bom; esses limites vêm de outras páginas da wiki.

## Relacionados

[[wiki/concepts/fine-tuning]] · [[wiki/concepts/llm-large-language-model]] · [[wiki/concepts/bajulacao-llm]] · [[wiki/concepts/rlcd]] · [[wiki/concepts/calibracao-de-probabilidade]]

## Key Sources

- [[wiki/sources/como-uma-llm-funciona-por-dentro]] — as quatro etapas (gerar, ranquear, reward model, maximizar a nota); alinhamento como "personalidade" do modelo
