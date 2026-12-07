---
type: concept
title: "Edições do Java: SE, ME e EE (Jakarta EE)"
aliases: ["Java SE", "Java ME", "Java EE", "Jakarta EE", "Java Standard Edition", "Java Micro Edition", "Java Enterprise Edition", "J2EE"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 2
tags: [java, java-se, java-me, java-ee, jakarta-ee, servlet, jpa, lang-managed]
skill: lang-managed
status: draft
---

# Edições do Java: SE, ME e EE (Jakarta EE)

A plataforma [[wiki/entities/java]] foi dividida em três edições ([[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]], [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]):

| Edição | Para quê | Situação hoje `[external]` |
|---|---|---|
| **Java ME** (Micro Edition) | Edição enxuta para embarcados, móveis e IoT | Legado; celulares antigos e cartões. Android não usa Java ME |
| **Java SE** (Standard Edition) | O core: linguagem, JVM e API padrão; desktop e servidores | É "o Java" de cada versão (Java 25 = Java SE 25). Documentação: https://docs.oracle.com/en/java/javase/25/ |
| **Java EE** (Enterprise Edition) | Conjunto de **especificações** corporativas sobre o SE: Servlet, JPA, CDI, JAX-RS, JMS | Virou **Jakarta EE**, na Eclipse Foundation |

O curso insiste: comece pelo SE, "o principal de tudo do Java".

## Java EE → Jakarta EE `[skill: lang-managed]`

- 2017: a Oracle doa o Java EE à Eclipse Foundation. A marca "Java" fica com a Oracle, daí o nome **Jakarta EE**.
- Jakarta EE 9 (2020): os pacotes mudam de `javax.*` para `jakarta.*` (`javax.persistence` → `jakarta.persistence`). É a quebra que obrigou a migração do Spring Boot 2 para o 3.
- Implementações: WildFly, Payara, Open Liberty, TomEE. Na prática, a maior parte do mercado usa Spring Boot, que implementa algumas especificações (Servlet via Tomcat embutido, JPA via Hibernate) sem ser servidor Jakarta EE completo ([[wiki/entities/spring-boot]]).

## Especificações citadas no curso

- **Servlet:** "a parte de requisições de servidor"; base de quase todo framework web Java.
- **JPA** (Jakarta Persistence): persistência com mapeamento objeto-relacional; o curso vai usar.

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
