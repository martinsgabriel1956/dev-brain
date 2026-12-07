---
type: concept
title: "LTS (Long Term Support) e cadência de versões do Java"
aliases: ["LTS", "Long Term Support", "versão LTS", "release cadence Java", "versões do Java"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 4
tags: [java, lts, versoes, release-cadence, suporte, lang-managed]
skill: lang-managed
status: draft
---

# LTS (Long Term Support) e cadência de versões do Java

Versão com **suporte longo** (correções de segurança e de bugs por vários anos), em oposição às versões intermediárias, suportadas só até a próxima sair. No [[wiki/entities/java]], o curso resume a regra: projeto real usa LTS; as intermediárias servem para a comunidade experimentar recursos novos ([[wiki/sources/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java]]).

## Como funciona hoje

- **Uma versão a cada seis meses** (março e setembro) desde o Java 10 (2018) `[external]`.
- **LTS:** 8 (2014), 11 (2018), 17 (2021), 21 (2023), 25 (2025). Entre 11 e 17 o intervalo era de três anos; em setembro de 2021 a Oracle passou a LTS **a cada dois anos**, fazendo do 21 a LTS seguinte ao 17 em vez do 23 `[external]` (https://blogs.oracle.com/java/post/moving-the-jdk-to-a-two-year-lts-cadence). A próxima, por essa cadência, é o 29 (2027).
- **Suporte:** a Oracle dá no mínimo oito anos de suporte pago a cada LTS (mesmo post). Uma não LTS recebe atualizações por seis meses.
- **LTS é decisão de fornecedor, não do OpenJDK:** a página do JDK 21 diz que ele "será LTS da maioria dos fornecedores" (Oracle, Eclipse Temurin, Amazon Corretto, Azul, Red Hat) `[external]` (https://openjdk.org/projects/jdk/21/).

## Tensões

- O curso fala em "aproximadamente de três em três anos" e em Java 8 como "a primeira LTS, por assim dizer"; as duas coisas são históricas, não a regra atual ([[wiki/sources/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java]]).
- "Nunca use não LTS" é regra de bolso. Times com CI forte acompanham as versões semestrais, ganhando recursos mais cedo ao custo de atualizar a cada seis meses; a pesquisa citada no post da Oracle punha entre um quarto e metade dos devs usando não LTS, metade deles em produção.
- Recursos costumam passar por *preview* em versões intermediárias e virar finais numa LTS (ex.: [[wiki/concepts/metodo-main-java|`void main()`]] do 21 ao 25), o que explica o "para experimentar" do curso.

## Mapa de recursos por versão

Ver [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]] (com correções por JEP).

## Relações

- Conceito geral de versionamento e compatibilidade: [[wiki/concepts/api-versioning]].

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java]]
- [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]]
- [[wiki/sources/curso-java-completo-cap-03-01-visao-geral-do-capitulo]]
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
