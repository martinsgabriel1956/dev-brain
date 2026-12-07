---
type: entity
title: "Eclipse (IDE)"
aliases: ["Eclipse", "Eclipse IDE"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 5
tags: [ide, java, ferramentas]
skill: cs-fundamentals
status: stub
---

# Eclipse (IDE)

[[wiki/concepts/ide]] "excelente para desenvolver aplicativos em várias linguagens, especialmente a linguagem Java", e a adotada no [[wiki/entities/curso-java-completo-nelio-alves]] ([[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]).

No projeto `exemplo-media-java`, o fonte fica em `src/Main.java` e o Eclipse grava o [[wiki/concepts/bytecode]] em `bin/Main.class`, que roda na JVM ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]). Alternativas citadas: NetBeans; hoje também IntelliJ IDEA e VS Code `[external]`.

## Primeiro projeto (cap. 03)

File → New → Java Project, nome sem espaço nem acento, **módulo desmarcado**; New → Class em `src`, sem pacote; Run As → Java Application mostra a saída na aba Console. O workspace guarda configuração interna em `.metadata`, que não se edita ([[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]). O mesmo fluxo roda o `void main()` do Java 25 ([[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]). O Eclipse compila com o próprio compilador incremental (ECJ), não com o `javac` `[external]`.

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]: primeiro projeto e Olá mundo
- [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]: `void main()` no Eclipse
