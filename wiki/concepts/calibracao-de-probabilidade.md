---
type: concept
title: "Calibração de Probabilidade"
aliases: ["calibração", "confiança calibrada", "probabilidade calibrada", "calibration", "ECE", "expected calibration error"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 1
tags: [ml, llm, calibracao, avaliacao, confianca, system-one-model]
skill: tech-mentor-ai
status: stub
---

# Calibração de Probabilidade

Um modelo é **calibrado** quando a confiança que ele declara bate com a frequência com que acerta: entre todas as respostas dadas com 90% de confiança, cerca de 90% estão certas. No gráfico de confiança declarada contra acerto observado, o modelo calibrado fica sobre a diagonal ([[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]). A métrica usual é o **ECE** (*expected calibration error*), a distância média até a diagonal `[external]`.

## Calibrar não é acertar mais

Calibração não reduz o erro. Ela torna o erro **detectável**. O uso prático é um *threshold*: abaixo de certa confiança, o código responde "não sei", manda para revisão humana ou usa um fallback ([[wiki/concepts/zero-erro-de-schema-nao-e-correcao-semantica]]). Dizer que "como tem calibração, a chance de alucinar é menor" mistura as duas coisas.

## Por que LLMs tendem a não ser calibrados

O RLHF premia respostas que as pessoas aprovam, e respostas confiantes são mais aprovadas. O modelo aprende a *soar* certo sem que isso tenha relação com acertar ([[wiki/concepts/bajulacao-llm]], [[wiki/concepts/alucinacao-llm]]). A resposta do [[wiki/entities/jev]] é treinar com recompensa por calibração ([[wiki/concepts/rlcd]]).

## Evidência sobre o Jev (2026, mista)

`[external]` Todos são preprints recentes, sem revisão por pares:
- **Avaliação do fornecedor:** ECE de 0,028 em 22 datasets de choice ([arXiv 2609.37647](https://arxiv.org/pdf/2609.37647)).
- **Auditoria independente:** superconfiança num cenário, 0,750 declarado contra 0,612 observado ([arXiv 2609.32160](https://arxiv.org/pdf/2609.32160)).
- **Baseline clássico:** uma regressão logística com temperatura empatou com o Jev no Banking77 ([Towards Data Science](https://towardsdatascience.com/scikit-learn-matched-or-beat-jevs-calibration-on-banking77)).
- **Julgamentos de relevância:** nenhum modelo testado saiu calibrado em relação aos avaliadores do TREC ([arXiv 2611.11480](https://arxiv.org/pdf/2611.11480)).

**Leitura:** a calibração tende a valer dentro da distribuição e não transfere de forma confiável entre domínios. Valide por caso de uso antes de confiar no threshold.

## Key Sources

- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: definição pelo desenho de confiança contra acerto; contraste RLCD × RLHF; threshold de "não sei".
