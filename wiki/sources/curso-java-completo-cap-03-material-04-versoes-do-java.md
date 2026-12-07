---
type: source
title: "Material de apoio: Versões do Java desde a 8 (Curso Java COMPLETO, cap. 03)"
aliases: ["04-versoes-do-java.md", "resumo das versões do Java Nelio"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, lts, versoes, records, virtual-threads, pattern-matching, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-material-04-versoes-do-java.md"
source_url: "https://github.com/devsuperior/curso-java"
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Material de apoio: Versões do Java desde a 8 (Curso Java COMPLETO, cap. 03)

## TL;DR

Arquivo `04-versoes-do-java.md` do repositório `devsuperior/curso-java`, citado na aula 02. Uma tabela das LTS (8/2014, 11/2018, 17/2021, 21/2023, 25/2025) e, da 25 para a 8, o ano de cada versão com dois ou três recursos marcantes. É o mapa de quando cada recurso do [[wiki/entities/java]] apareceu, de lambdas (8) e `var` (10) a records (16), sealed classes (17) e virtual threads (21).

## Key Claims (resumo por versão)

| Versão | Ano | Destaques no material |
|---|---|---|
| 8 LTS | 2014 | Lambdas, Streams API, `java.time` |
| 9 | 2017 | Módulos (Jigsaw) ([[wiki/concepts/modulo-java-jpms]]) |
| 10 | 2018 | `var` |
| 11 LTS | 2018 | HTTP Client, métodos novos de String e Files, remoção de módulos legados |
| 12 | 2019 | Melhorias no G1 GC |
| 13 | 2019 | Text Blocks (prévia) |
| 14 | 2020 | Switch expressions, Records (prévia) |
| 15 | 2020 | Text Blocks finais, sealed (prévia) |
| 16 | 2021 | Records finais |
| 17 LTS | 2021 | Sealed classes, GC, nova API de Random |
| 18 | 2022 | Simple Web Server, UTF-8 padrão |
| 19 | 2022 | Virtual Threads (prévia), "estruturas de dados imutáveis" |
| 20 | 2023 | Loom |
| 21 LTS | 2023 | Virtual Threads finais, Sequenced Collections, pattern matching |
| 22 | 2024 | Performance, pattern matching |
| 23 | 2024 | "Melhorias em virtual threads" |
| 24 | 2025 | "Aprimoramentos em APIs de Collections" |
| 25 LTS | 2025 | Estabilidade, Loom |

## Entities

- [[wiki/entities/java]], [[wiki/entities/devsuperior]], [[wiki/entities/nelio-alves]]

## Concepts

- [[wiki/concepts/lts-long-term-support]], [[wiki/concepts/modulo-java-jpms]], [[wiki/concepts/metodo-main-java]], [[wiki/concepts/thread]]

## Precisões (conferidas contra as JEPs) `[external]`

Fonte das JEPs: https://openjdk.org/projects/jdk/ (páginas de cada release). Confiança alta salvo onde indicado.

- **Bate:** 8, 9, 10, 11, 12 (JEPs 344/346 de G1), 13, 14 (JEP 361 finaliza switch expressions), 15, 16 (JEP 395), 17 (JEP 409 sealed, JEP 356 geradores aleatórios), 18 (JEP 400 UTF-8, JEP 408 Simple Web Server), 21 (JEP 444 virtual threads, JEP 431 Sequenced Collections, JEPs 440/441 record patterns e pattern matching para switch).
- **Java 19, "estruturas de dados imutáveis":** não há JEP com isso. O 19 trouxe virtual threads em prévia (JEP 425), record patterns em prévia (JEP 405), structured concurrency em incubação e a Foreign Function & Memory API em prévia.
- **Java 23, "melhorias em virtual threads":** impreciso. O 23 trouxe Markdown em comentários de documentação (JEP 467), tipos primitivos em patterns e import de módulos em prévia. A melhoria grande de virtual threads (não prender a thread de plataforma em `synchronized`, JEP 491) é do **24**.
- **Java 24, "APIs de Collections":** impreciso. O destaque de API do 24 são os Stream Gatherers finais (JEP 485), além da Class-File API (JEP 484) e da JEP 491 acima.
- **Java 22:** "pattern matching" corresponde às variáveis e patterns sem nome `_` (JEP 456); o 22 também finalizou a Foreign Function & Memory API (JEP 454).
- **Java 25:** o material omite justo o que o curso usa na aula 07: arquivos-fonte compactos e métodos `main` de instância finais (JEP 512) ([[wiki/concepts/metodo-main-java]]). Também finalizou Scoped Values (JEP 506, Loom), import de módulos (JEP 511) e corpos de construtor flexíveis (JEP 513).

## Continuação

- Aula que cita o material: [[wiki/sources/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java]]
