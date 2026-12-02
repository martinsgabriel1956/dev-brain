---
type: concept
title: "Programação Procedural"
aliases: ["programação procedural", "procedural programming", "programação estruturada", "structured programming"]
date_created: 2026-11-03
date_updated: 2026-12-02
source_count: 4
tags: [paradigma, programacao-procedural, programacao-estruturada, goto, historia-do-software]
skill: tech-mentor-backend
status: stub
---

# Programação Procedural

Paradigma em que o programa é uma lista de instruções, em sequência, com dados e funções normalmente separados. Fortran, COBOL e C ajudaram a popularizá-lo, segundo [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]].

## Programação estruturada

A fonte trata a programação estruturada como subconjunto da procedural: uma disciplina com regras mais rígidas de fluxo de controle. A crítica ao `goto` ficou conhecida pela carta de [[wiki/entities/edsger-dijkstra|Dijkstra]], e o alvo era o [[wiki/concepts/code-espaguete|código espaguete]]. Para o autor, foi mais uma mudança de maturidade do que de tecnologia: dividir um problema grande em menores, com responsabilidades claras.

## Relação com a POO

Procedural também tem mecanismos de modularização. A [[wiki/concepts/programacao-orientada-a-objetos|POO]] não inventou a modularidade; para a fonte, seu mérito foi estruturar responsabilidades e relações de forma mais direta como abstração.

## No JavaScript Ninja, semana 8, vídeo 02

Em [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]], Java aparece como exemplo do estilo em que "você vai passando as instruções [...] e eles vão executando linha a linha", em oposição à programação funcional, "um pouco mais dinâmica". `[external]` O eixo é imperativo × declarativo: JavaScript também executa linha a linha, e Java ganhou lambdas no Java 8 (2014).

## Key sources

- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — procedural e estruturada como antecedentes da POO
- [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]]: JavaScript Ninja, semana 8, vídeo 02: Java como estilo de instruções linha a linha, contra o funcional
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: Martin conta só a estruturada como paradigma
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]: Dijkstra, Böhm-Jacopini e decomposição funcional
