---
type: concept
title: "Os Dois Valores do Software (Comportamento e Estrutura)"
aliases: ["dois valores do software", "a tale of two values", "comportamento vs estrutura", "behavior and structure", "escopo vs formato da mudança", "lutar pela arquitetura"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 1
tags: [arquitetura-de-software, clean-architecture, uncle-bob, custo-de-mudanca, stakeholders, priorizacao]
skill: tech-mentor-backend
status: draft
---

# Os Dois Valores do Software

Capítulo 2 de *Clean Architecture* ([[wiki/entities/uncle-bob]]): todo sistema entrega dois valores aos stakeholders.

| Valor | O que é | Quem enxerga |
|---|---|---|
| **Comportamento** | Fazer a máquina cumprir os requisitos e corrigir os bugs | Stakeholders, executivos, gestão |
| **Estrutura** | Manter o software "soft": fácil de mudar | Quase só os desenvolvedores |

## Escopo, não formato

O custo de uma mudança deveria ser proporcional ao seu **escopo**, não ao seu **formato**. Quando a estrutura favorece certos formatos de mudança, pedidos do mesmo tamanho ficam cada vez mais caros: para o stakeholder, é um fluxo de mudanças parecidas; para o desenvolvedor, peças de quebra-cabeça cada vez mais difíceis de encaixar. É a rigidez de [[wiki/concepts/sintomas-de-design-podre]] vista de fora.

## O valor maior: o exercício dos extremos

- Sistema que funciona perfeitamente e não pode ser mudado: perde valor quando os requisitos mudam, e eles sempre mudam.
- Sistema que não funciona mas é fácil de mudar: pode ser mudado até funcionar, e continuar acompanhando os requisitos.

Conclusão de Martin: a estrutura é o valor maior. Um sistema "praticamente impossível de mudar" vale quase nada no médio prazo.

## Urgente × importante

`[external]` No mesmo capítulo, Martin usa a [[wiki/concepts/matriz-de-eisenhower]]: o comportamento é urgente mas nem sempre importante; a arquitetura é importante mas quase nunca urgente. O erro comum é promover o urgente-não-importante (features) acima do importante-não-urgente (estrutura) ([resumo do cap. 2, Rob Richardson](https://rob-richardson.gitbook.io/software-engineering/clean-architecture/part-1/2-a-tale-of-two-values)).

## Lutar pela arquitetura

Como a gestão não enxerga a estrutura, defender a arquitetura é parte do trabalho do desenvolvedor, que também é stakeholder do sistema. A forma de defender pode ser a de [[wiki/concepts/dev-e-negocio]]: traduzir estrutura em custo e prazo, como no estudo de caso de [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]].

## Relacionado

- [[wiki/concepts/arquitetura-de-software]]: objetivo da arquitetura (minimizar recursos humanos)
- [[wiki/concepts/clean-architecture]]
- [[wiki/concepts/tech-debt]]: o custo de priorizar só comportamento

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software]]: os dois valores, escopo × formato, exercício dos extremos e "lutar pela arquitetura" (sem a matriz de Eisenhower)
