---
type: entity
title: "Edsger Dijkstra"
aliases: ["Dijkstra", "EWD"]
date_created: 2026-06-01
date_updated: 2026-12-02
source_count: 6
tags: [cs-fundamentals, linguagem, programacao, matematica, fluxo-de-controle]
skill: cs-fundamentals
status: stub
---

# Edsger Dijkstra

Cientista da computação holandês (1930–2002). Criador do algoritmo de caminho mínimo (Dijkstra's algorithm), Turing Award 1972. Defensor rigoroso da programação formal e da precisão matemática em software.

## Argumento sobre linguagem natural em programação

Dijkstra criticava a presunção de que programar em linguagem natural seria mais fácil ou mais poderoso. Seu argumento, via analogia com a notação matemática:

> Uma linguagem de programação é uma interface propositalmente pequena, com número limitado de instruções e estrutura rígida. Ao remover tudo de humano e deixar só o necessário para executar a tarefa, a linguagem se torna mais poderosa — não menos.

Exemplo direto: `let x = 0` é mais curto, mais preciso e menos ambíguo do que "inicialize uma variável com valor zero" ou "defina um número zero".

## Relevância para LLMs

O argumento de Dijkstra prediz exatamente o comportamento observado em LLMs: uma LLM replicará as ambiguidades presentes na descrição em linguagem natural. Se o texto não especifica mutabilidade, validação ou paralelismo, o código gerado também não especificará.

## Go To Statement Considered Harmful (1968)

O manifesto mais citado contra o [[wiki/concepts/code-espaguete|código espaguete]]. Dijkstra argumentou que o uso irrestrito de `goto` produzia programas cujo [[wiki/concepts/fluxo-de-controle|fluxo de controle]] era impossível de rastrear — exatamente a "lata de espaguete" que [[wiki/entities/richard-hamming|Hamming]] descrevia. A carta ajudou a fundar a programação estruturada e a substituir saltos arbitrários por `if`/`while`/`for`. Ver [[wiki/sources/codigo-espaguete-wikipedia]].

## Provar programas (Clean Architecture, cap. 4)

Na leitura de [[wiki/entities/uncle-bob]], recontada em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]], o problema do `goto` não era só legibilidade: Dijkstra queria provar programas como Euclides prova teoremas, e o `goto` indiscriminado impedia dividir o programa em partes prováveis. As provas nunca vieram; ficou a [[wiki/concepts/programacao-estruturada]] e a ideia de que testes mostram a presença de bugs, não a ausência. Anedota: entrou em 1952 no Centro de Matemática de Amsterdam e, no casamento, não pôde declarar "programador" como profissão.

## Key sources

- [[wiki/sources/logica-de-programacao-o-que-e-de-verdade]] — argumento sobre notação matemática vs. linguagem natural
- [[wiki/sources/codigo-espaguete-wikipedia]] — "Go To Statement Considered Harmful" como origem da luta contra o código espaguete
- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — a carta sobre `goto` como marco da programação estruturada; [external] [publicada na CACM em março de 1968](https://en.wikipedia.org/wiki/Considered_harmful), com título dado pelo editor Niklaus Wirth
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: carta de 1968 na linha do tempo dos paradigmas
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: a limitação teórica do goto como base da programação estruturada
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]: biografia (Amsterdam, 1952), projeto de provar programas, Böhm-Jacopini e a carta de 1968
