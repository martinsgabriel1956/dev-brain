---
type: source
title: "O que é preciso para se fazer um programa de computador (Curso Java COMPLETO, cap. 02, aula 02)"
aliases: ["Nelio Alves cap 02 aula 02", "quatro coisas para fazer um programa"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [linguagem-de-programacao, ide, compilador, maquina-virtual, fundamentos, curso, java, lang-managed]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# O que é preciso para se fazer um programa de computador (Curso Java COMPLETO, cap. 02, aula 02)

## TL;DR

Aula-mapa do capítulo. [[wiki/entities/nelio-alves]] lista as quatro coisas para fazer um programa: (1) uma [[wiki/concepts/linguagem-de-programacao]], conjunto de regras léxicas e sintáticas (no curso, [[wiki/entities/java]]); (2) uma [[wiki/concepts/ide]], software para editar e testar o programa; (3) um [[wiki/concepts/compilador]], que transforma [[wiki/concepts/codigo-fonte-e-codigo-objeto|código fonte em código objeto]]; (4) um gerador de código ou uma [[wiki/concepts/maquina-virtual]], que permite o programa ser executado (no Java, máquina virtual). Cada item vira uma aula do capítulo.

## Key Claims

- Linguagem de programação: "um conjunto de regras lexicais e sintáticas para se escrever um programa".
- A IDE está para o programa como o navegador está para a internet e o processador de texto para o documento.
- Código fonte é o que o programador escreve; código objeto é "um código que vai poder ser executado".
- Gerador de código ou máquina virtual, "dependendo do caso"; Java usa máquina virtual.

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/curso-java-completo-nelio-alves]], [[wiki/entities/java]]

## Concepts

- [[wiki/concepts/linguagem-de-programacao]], [[wiki/concepts/ide]], [[wiki/concepts/compilador]], [[wiki/concepts/codigo-fonte-e-codigo-objeto]], [[wiki/concepts/maquina-virtual]], [[wiki/concepts/modelos-de-execucao]]

## Precisões e tensões com a wiki

- **A IDE não é obrigatória:** dá para escrever num editor qualquer e rodar `javac Main.java` e `java Main` no terminal; desde o Java 11, `java Main.java` compila e roda um arquivo só `[external]` (JEP 330, https://openjdk.org/jeps/330). A IDE é conveniência, não requisito.
- **"Gerador de código" é termo do curso:** na teoria de compiladores, *geração de código* é a última fase do próprio compilador `[skill: cs-fundamentals]`; o que junta código objeto num executável é o **linker** (ligador), a quarta fase de [[wiki/concepts/pipeline-de-compilacao]]. Detalhe em [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]].
- O item (3) deixa de fora o interpretador puro, que aparece só na aula 05 como terceira via; a lista de quatro itens descreve os modelos compilado e híbrido.

## Continuação

- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]
