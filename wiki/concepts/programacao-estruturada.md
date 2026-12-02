---
type: concept
title: "Programação Estruturada"
aliases: ["structured programming", "programação estruturada", "sequência seleção iteração", "go to considered harmful", "decomposição funcional"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 3
tags: [paradigma, programacao-estruturada, goto, dijkstra, fluxo-de-controle, testes, falseabilidade]
skill: tech-mentor-backend
status: draft
---

# Programação Estruturada

Paradigma que disciplina o desvio de controle direto: no lugar do `goto` irrestrito, só sequência, seleção (`if/else`) e iteração (laços). É o primeiro dos três [[wiki/concepts/paradigmas-de-programacao]] na leitura de [[wiki/entities/uncle-bob]] e o fundamento algorítmico dos módulos.

## Origem: provar programas

[[wiki/entities/edsger-dijkstra]] queria provar programas como Euclides prova teoremas: cada algoritmo provado, o sistema correto por construção. O `goto` indiscriminado impedia dividir o programa em partes prováveis. Böhm e Jacopini (1966) mostraram que sequência, seleção e iteração bastam para escrever qualquer programa, e Dijkstra percebeu que eram justamente as estruturas que tornavam a prova possível. Em 1968 veio a carta "Go To Statement Considered Harmful" ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]).

A mesma carta é lida em [[wiki/concepts/code-espaguete]] como argumento de legibilidade; aqui o argumento é de provabilidade.

## Decomposição funcional

Problema grande → funções de alto nível → funções de baixo nível, recursivamente, cada uma com as estruturas restritas. É o tijolo, não o prédio: Martin usa a ideia para chegar a componentes testáveis, não como arquitetura. Ver [[wiki/concepts/decomposicao-de-problemas]].

## Ciência no lugar da matemática

As provas formais nunca vieram. O que ficou foi a falseabilidade: testes não provam que o código está certo, só falham em provar que está errado, e cada falha em refutar aumenta a confiança ("Tests show the presence, not the absence, of bugs", cap. 4). O valor da programação estruturada hoje é produzir unidades falsificáveis, ou seja, testáveis. Ver [[wiki/concepts/tdd]] e [[wiki/concepts/provar-que-corrigiu]].

## Relacionado

- [[wiki/concepts/fluxo-de-controle]]
- [[wiki/concepts/programacao-procedural]]: a wiki trata as duas juntas

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: a carta de 1968 na linha do tempo; a estruturada veio por último
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: disciplina sobre o desvio de controle direto
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]: Dijkstra, Böhm-Jacopini, decomposição funcional, testes como falsificação
