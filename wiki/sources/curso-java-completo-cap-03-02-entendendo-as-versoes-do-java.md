---
type: source
title: "Entendendo as versões do Java (Curso Java COMPLETO, cap. 03, aula 02)"
aliases: ["Nelio Alves cap 03 aula 02", "versões LTS do Java"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, lts, versoes, release-cadence, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java.md"
source_url: "https://github.com/devsuperior/curso-java"
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Entendendo as versões do Java (Curso Java COMPLETO, cap. 03, aula 02)

## TL;DR

[[wiki/entities/nelio-alves]] explica o esquema de versões do [[wiki/entities/java]]: há versões [[wiki/concepts/lts-long-term-support|LTS]] (Long Term Support), com suporte por vários anos, e versões intermediárias "passageiras" entre elas (22, 23, 24 entre a 21 e a 25). Regra do curso: projeto real usa sempre LTS; as intermediárias servem para a comunidade experimentar recursos novos e saem "do mercado" quando chega a próxima. O curso acompanha sempre a última LTS (hoje a 25). O resumo por versão está no material [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]].

## Key Claims

- Java 8 "foi a primeira versão LTS, por assim dizer".
- "Aproximadamente de três em três anos" sai uma LTS; exemplos: 25 (2025), 21 (2023).
- "Nunca você deve usar uma versão que não seja LTS", como 26 ou 27.
- Versões não LTS existem para disponibilizar recurso novo e são retiradas quando sai a seguinte.
- O conteúdo do curso fica compatível com a última LTS.

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/java]], [[wiki/entities/devsuperior]], [[wiki/entities/github]]

## Concepts

- [[wiki/concepts/lts-long-term-support]]

## Precisões e tensões com a wiki

- **Três ou dois anos?** A própria fala se contradiz: 17 (2021), 21 (2023), 25 (2025) estão a dois anos de distância. A cadência de três anos valeu para 11 (2018) → 17 (2021); em setembro de 2021 a Oracle passou a LTS a cada dois anos `[external]` (https://blogs.oracle.com/java/post/moving-the-jdk-to-a-two-year-lts-cadence). Confiança alta.
- **"Primeira LTS":** o rótulo LTS nasceu com a cadência semestral de 2018 (Java 10 em diante); o Java 8 foi enquadrado como LTS depois, por ter suporte longo. Daí o "por assim dizer" `[external]` (https://www.oracle.com/java/technologies/java-se-support-roadmap.html).
- **"Retirada do mercado":** a versão não LTS continua baixável; o que acaba é o suporte, que dura seis meses, até a próxima versão `[external]`.
- **"Nunca":** regra de bolso razoável. Em 2026, projetos novos devem mirar 21 ou 25; frameworks como Spring Boot 3 exigem no mínimo 17 `[skill: lang-managed]`.

## Continuação

- [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]
