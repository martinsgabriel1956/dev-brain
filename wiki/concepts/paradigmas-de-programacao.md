---
type: concept
title: "Paradigmas de Programação (como restrições)"
aliases: ["paradigmas de programação", "paradigma de programação", "programming paradigms", "paradigm overview", "três paradigmas"]
date_created: 2026-12-02
date_updated: 2026-12-10
source_count: 4
tags: [paradigma, programacao-estruturada, programacao-orientada-a-objetos, programacao-funcional, clean-architecture, uncle-bob]
skill: tech-mentor-backend
status: draft
---

# Paradigmas de Programação

Na leitura de [[wiki/entities/uncle-bob]] (cap. 3 de *Clean Architecture*), um paradigma não dá poder novo ao programador: tira um poder e impõe uma disciplina.

| Paradigma | O que retira | Disciplina | Interesse da arquitetura |
|---|---|---|---|
| [[wiki/concepts/programacao-estruturada]] | `goto` | desvio de controle direto | função (fundamento algorítmico dos módulos) |
| [[wiki/concepts/programacao-orientada-a-objetos]] | ponteiro para função manual | desvio de controle indireto ([[wiki/concepts/polimorfismo]]) | separação de componentes (cruzar limites arquiteturais) |
| [[wiki/concepts/programacao-funcional]] | atribuição | [[wiki/concepts/imutabilidade]] | gerenciamento de dados |

## Ordem invertida

Descoberta: funcional (cálculo lambda em 1936, Lisp em 1958) → OO (Simula, 1966/67) → estruturada (Dijkstra, 1968). Adoção: estruturada → OO → funcional, que só ficou popular recentemente ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]).

## "Não dá para tirar mais nada"

Os três apareceram num intervalo de uns 15 anos e nenhum paradigma formal novo surgiu desde então. A hipótese de Martin: sobrou pouco para tirar ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]). `[external]` A conta deixa fora o paradigma lógico (Prolog, 1972).

## Outras leituras na wiki

As páginas de cada paradigma os descrevem pelo que oferecem (funções puras, objetos com dados e comportamento). A leitura de Martin é pelo que proíbem, e é a que serve à arquitetura. [[wiki/concepts/programacao-procedural]] junta procedural e estruturada; Martin conta só a estruturada.

## O fecho: nada mais, nada menos

A aula 10 resume os três paradigmas pela tabela acima e fecha com a Parte II do livro: desde [[wiki/entities/alan-turing]], os programas continuam feitos de sequência, seleção, iteração e indireção ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]). Na funcional, o interesse de arquitetura que a aula destaca é a concorrência, e a saída é a [[wiki/concepts/segregacao-de-mutabilidade]].

## Depois dos tijolos

Na metáfora de Martin, os paradigmas são os tijolos; dá para fazer bagunça mesmo com tijolos bem feitos, e o [[wiki/concepts/solid]] é o passo seguinte ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]).

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: a ordem de descoberta, de Hilbert ao Smalltalk
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: paradigmas como restrições e o mapeamento para a arquitetura
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: o resumo dos três paradigmas e o fecho da Parte II
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: os paradigmas como tijolos, o SOLID como passo seguinte
