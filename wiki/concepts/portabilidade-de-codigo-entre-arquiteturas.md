---
type: concept
title: "Portabilidade de Código entre Arquiteturas"
aliases: ["interoperabilidade de arquitetura", "compile once, target many", "portabilidade de C"]
date_created: 2026-10-14
date_updated: 2026-12-15
source_count: 3
tags: [lang-systems, portabilidade, compiladores, historia, c]
skill: lang-systems
status: draft
---

# Portabilidade de Código entre Arquiteturas

Poder pegar o **mesmo programa** e compilá-lo para máquinas/[[wiki/concepts/isa-instruction-set-architecture|ISAs]] diferentes. Para o apresentador de [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]] é *o* ganho central do [[wiki/concepts/alto-nivel-vs-baixo-nivel|alto nível]] e foi **revolucionário**: antes, mudar de fabricante significava reescrever o programa (ou ter um tradutor) e o fabricante distribuía dialetos e compiladores próprios (BCPL, PL/M). Com [[wiki/concepts/linguagem-c]] como "dialeto universal", cada arquitetura tem um [[wiki/concepts/compilador]] e o ideal é **corrigir uma vez, corrigir para todos** — o peso sai do fabricante e vai para o compilador.

Preço: ao se afastar do hardware, a linguagem precisa de conceitos abstratos (funções, ponteiros, unions) e herda [[wiki/concepts/comportamento-indefinido]]. Para o que não é portável, mistura-se [[wiki/concepts/assembly]]. Interface binária comum: [[wiki/concepts/abi]] (a de C é a "universal"). Origem histórica: [[wiki/concepts/dependencia-de-caminho-em-tecnologia]].

## O que prende um programa em assembly

Em [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]], são duas amarras: a **arquitetura** (instruções e registradores x86-64) e o **sistema operacional** (números e convenção das syscalls do Linux). Mudar qualquer uma exige reescrever. O autor usa isso para valorizar quem mantém linguagens cross-platform.

## Key sources

- [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]]
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: código preso à ISA e ao sistema operacional

## Três respostas à portabilidade (Curso Java COMPLETO)

Nelio Alves compara: o executável compilado é específico do sistema operacional e exige recompilar; a linguagem interpretada leva o mesmo fonte, trocando o interpretador; a híbrida leva o mesmo [[wiki/concepts/bytecode]], trocando a [[wiki/concepts/maquina-virtual]] ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]], [[wiki/concepts/modelos-de-execucao]]). O curso fala só em sistema operacional; esta página lembra que a CPU também conta.

## Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
