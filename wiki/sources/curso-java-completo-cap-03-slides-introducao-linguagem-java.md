---
type: source
title: "Slides: Introdução à linguagem Java (Curso Java COMPLETO, cap. 03)"
aliases: ["introducao-linguagem-java.pdf", "slides Nelio Alves cap 03", "Curso Java e OO slides"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [slides, java, lts, java-se, java-ee, java-me, jvm, bytecode, jit, pacote, modulo, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-slides-introducao-linguagem-java.md"
source_url: "http://devsuperior.com.br"
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Slides: Introdução à linguagem Java (Curso Java COMPLETO, cap. 03)

## TL;DR

PDF de 11 páginas (21 slides) que acompanha o capítulo do [[wiki/entities/curso-java-completo-nelio-alves]]. Título do slide de abertura: "Curso Java e OO", com o site da [[wiki/entities/devsuperior]]. Cobre versões ([[wiki/concepts/lts-long-term-support|LTS]]), contextualização (o que é Java, histórico, aspectos notáveis, [[wiki/concepts/edicoes-do-java|edições]], documentação do Java SE 25, JVM), os três diagramas de [[wiki/concepts/modelos-de-execucao]] com código em C++, PHP e Java, o **modelo de execução** com [[wiki/concepts/compilacao-jit|JIT]], a estrutura de uma aplicação (classe → [[wiki/concepts/pacote-java|pacote]] → [[wiki/concepts/modulo-java-jpms|módulo]] → aplicação) e um link para o material de instalação do JDK.

## Key Claims

- "LTS - Long Term Support".
- Java: linguagem (regras sintáticas) e plataforma (bibliotecas/API e ambientes de execução).
- Problemas resolvidos: ponteiros e gerenciamento de memória, portabilidade falha, dispositivos diversos e **custo** (este último não aparece na fala).
- Criada pela [[wiki/entities/sun-microsystems]] no meio da década de 1990; adquirida pela [[wiki/entities/oracle]] em 2010.
- Edições: ME (embarcados, móveis, IoT), SE (core, desktop e servidores), EE (aplicações corporativas).
- Documentação: https://docs.oracle.com/en/java/javase/25/.
- Bytecode é "platform agnostic"; uma JVM por SO.
- Modelo de execução: código-fonte → compilador → bytecode (representação intermediária) → **compilação just-in-time (JIT), "mais rápido que a interpretação"** → código de máquina, dentro da JVM.
- "Módulo (Java 9+) = agrupamento lógico de pacotes relacionados; Runtime = agrupamento físico".

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/curso-java-completo-nelio-alves]], [[wiki/entities/devsuperior]], [[wiki/entities/java]], [[wiki/entities/sun-microsystems]], [[wiki/entities/oracle]], [[wiki/entities/php]]

## Concepts

- [[wiki/concepts/lts-long-term-support]], [[wiki/concepts/edicoes-do-java]], [[wiki/concepts/jdk-jre-jvm]], [[wiki/concepts/modelos-de-execucao]], [[wiki/concepts/bytecode]], [[wiki/concepts/compilacao-jit]], [[wiki/concepts/pacote-java]], [[wiki/concepts/modulo-java-jpms]]

## O que os slides têm além da fala

- **"Custo"** como quarto problema resolvido pelo Java.
- **Código** dos três diagramas. O programa Java dos slides tem `package course;`, `Scanner` e `printf("Average = %.2f%n", ...)`.
- **Diagrama do modelo de execução** com a seta "JIT" entre bytecode e código de máquina.
- **Link da documentação** do Java SE 25 e do material `05-instalacao-jdk.md`, que cobre a instalação do JDK (sem aula transcrita aqui).
- O banner "3 Billion Devices Run Java" do instalador antigo, ilustrando "roda em vários tipos de dispositivos".

## Precisões

- **Bug no código Java do slide:** `x` e `y` são `double`, mas são lidos com `sc.nextInt()`. Compila (o `int` é promovido para `double`), mas o usuário não pode digitar "2.5": `nextInt` lança `InputMismatchException`. O correto é `sc.nextDouble()`, como no programa do cap. 02 ([[wiki/entities/java]]). Note também que `Scanner` usa o locale do sistema: em pt-BR o separador decimal esperado é vírgula `[external]`.
- **Links legados:** `oracle.com/technetwork/java/javase|javame|javaee` redirecionam ou morreram; Java EE virou Jakarta EE (https://jakarta.ee) ([[wiki/concepts/edicoes-do-java]]) `[external]`.
- **Título:** o slide diz "Curso Java e OO" (DevSuperior), enquanto o cap. 02 abria com "Curso Java COMPLETO" (educandoweb). A wiki mantém o nome de entidade já criado.

## Aulas do capítulo

1. [[wiki/sources/curso-java-completo-cap-03-01-visao-geral-do-capitulo]]
2. [[wiki/sources/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java]] (+ material [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]])
3. [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]
4. [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]
5. [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]
6. [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
7. [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]
