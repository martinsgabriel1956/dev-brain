---
type: concept
title: "Dados vs Intuição"
aliases: ["data vs intuition", "HiPPO effect", "HIPPO", "experimento vs opinião"]
date_created: 2026-04-22
date_updated: 2026-11-30
source_count: 3
tags: [tomada-de-decisão, dados, experimentação, produto, cultura]
skill: tech-mentor-leadership
status: stable
---

# Dados vs Intuição

Em contextos de inovação e decisões de produto, dados coletados empiricamente superam a intuição — especialmente a intuição da pessoa mais sênior ou bem paga da sala.

## HiPPO Effect

**HiPPO** = *Highest Paid Person's Opinion* — a tendência de decisões seguirem a opinião de quem tem mais autoridade, não de quem tem mais evidência.

Princípio oposto: *"Don't listen to the HiPPO."*

> "Quanto menos dados disponíveis, mais fortes ficam as opiniões."

## Caso Amazon (~2000)

- Engenheiro propôs adicionar recomendações de produto durante o checkout
- Executivo sênior (HiPPO) intui que era péssima ideia — confundiria e distrairia o usuário, reduzindo conversão
- Amazon tinha cultura de experimentação: rodaram um experimento pequeno apenas para coletar dados
- Resultado positivo → bilhões em receita adicional → múltiplas patentes derivadas

O experimento custava pouco. A decisão sem dados custaria a feature inteira.

## Quando dados ganham de intuição

| Contexto | Vantagem dos dados |
|---|---|
| Ideias inovadoras | Intuição não tem referência — é palpite sem calibração |
| Comportamento do usuário | Usuários fazem o que fazem, não o que dizem que fazem |
| Efeitos de segunda ordem | Intuição não consegue rastrear causas encadeadas |
| Escala | O que funciona para 10 usuários pode falhar para 10 milhões |

## Quando intuição ainda tem valor

- Decisões irreversíveis onde experimento é impossível ou antiético
- Direção estratégica de longo prazo (dados históricos não predizem descontinuidades)
- Contextos sem tempo para coletar dados (emergências)

## Ver também

- [[wiki/concepts/principio-da-inversao]] — hábito ruim nº 1: nunca questionar líderes
- [[wiki/concepts/feature-flags]] — habilita experimentos seguros em produção

## Sistema 1 Propõe, Sistema 2 Corrige

Em [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]], a intuição ("Sistema 1", com referência a Kahneman) sugere hashmap. O raciocínio deliberado identifica a falha (memória volátil), e uma pesquisa com IA confirma a escolha antes de implementar.

## Kahneman Aplicado a Modelos de IA

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], System 1 e System 2 servem para separar modelos que decidem num reflexo (tipo [[wiki/entities/jev]]) de modelos que raciocinam passo a passo (LLMs).

## Key Sources

- [[wiki/sources/principio-da-inversao-programador]]
- [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]: intuição de hashmap corrigida por raciocínio e pesquisa
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: System 1/2 como critério para escolher modelo
