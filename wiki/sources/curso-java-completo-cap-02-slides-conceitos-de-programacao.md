---
type: source
title: "Slides: Introdução sobre programação (Curso Java COMPLETO, cap. 02)"
aliases: ["02-conceitos-de-programacao.pdf", "slides Nelio Alves cap 02"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [slides, algoritmo, linguagem-de-programacao, ide, compilador, bytecode, maquina-virtual, curso, java, lang-managed]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-02-slides-conceitos-de-programacao.md"
source_url: "http://educandoweb.com.br"
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Slides: Introdução sobre programação (Curso Java COMPLETO, cap. 02)

## TL;DR

PDF de 18 páginas (dois slides por página) que acompanha as cinco aulas do capítulo do [[wiki/entities/curso-java-completo-nelio-alves]]. Traz o texto que as aulas leem e o que elas só mostram: os oito passos de lavar roupa, os quadros de léxica (`main`/`maim`) e sintática (`x = 2 + y;` × `x = + 2 y;`), o código completo do programa da média em C, C++, C# e [[wiki/entities/java]], os três diagramas de [[wiki/concepts/modelos-de-execucao]], o quadro de vantagens com setas e a pilha em camadas (código → executável/interpretador/[[wiki/concepts/maquina-virtual]] → SO → hardware).

## Key Claims

- Algoritmo: "sequência finita de instruções para se resolver um problema"; "aplica-se a diversas áreas de conhecimento" ([[wiki/concepts/algoritmo]]).
- Automação: "utilizar máquina(s) para executar o procedimento desejado de forma automática ou semiautomática" ([[wiki/concepts/automacao]]).
- "Programas de computador **são algoritmos** executados pelo computador (em linhas gerais)"; mas só algoritmos computacionais.
- As quatro necessidades: [[wiki/concepts/linguagem-de-programacao]], [[wiki/concepts/ide]], [[wiki/concepts/compilador]], gerador de código ou máquina virtual.
- Compilação: análise léxica + sintática no compilador, geração de código no build. Interpretação: tudo "sob demanda". Híbrida: pré-compilação para [[wiki/concepts/bytecode]] e geração de código sob demanda na VM.
- Linguagens típicas: C, C++ (compilação); PHP, JavaScript, Python, Ruby (interpretação); Java (JVM), C# (Microsoft .NET Framework) (híbrida).

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/curso-java-completo-nelio-alves]], [[wiki/entities/java]], [[wiki/entities/eclipse-ide]], [[wiki/entities/php]], [[wiki/entities/javascript]]

## Concepts

- [[wiki/concepts/algoritmo]], [[wiki/concepts/automacao]], [[wiki/concepts/hardware-e-software]], [[wiki/concepts/linguagem-de-programacao]], [[wiki/concepts/ide]], [[wiki/concepts/codigo-fonte-e-codigo-objeto]], [[wiki/concepts/compilador]], [[wiki/concepts/modelos-de-execucao]], [[wiki/concepts/bytecode]], [[wiki/concepts/maquina-virtual]]

## O que os slides têm além da fala

- **Código completo** dos quatro programas da média (na fala, só "desse jeito que está mostrado aqui"). Em todos, `media = (x + y) / 2.0`; o literal `2.0` força divisão em ponto flutuante.
- **Ruby** na lista de linguagens e na de interpretadas; a fala não cita.
- **Pilha em camadas** como tabela: a coluna híbrida é a única com uma camada a mais (fonte acima do bytecode), o que mostra a pré-compilação fora da máquina do usuário.
- O título do PDF é "Capítulo: Introdução sobre programação"; o arquivo se chama `02-conceitos-de-programacao.pdf`, daí o "cap. 02" desta wiki.

## Precisões e tensões com a wiki

- As precisões de conteúdo (linker como "gerador de código", interpretação como implementação, JIT na JVM, CLR × .NET Framework, `maim` como identificador válido) estão nas sources das aulas: [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]] e [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]].

## Aulas do capítulo

1. [[wiki/sources/curso-java-completo-cap-02-01-algoritmo-automacao-programa-de-computador]]
2. [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]
3. [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]
4. [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]
5. [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
