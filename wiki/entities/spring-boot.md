---
type: entity
title: "Spring Boot"
aliases: ["Spring", "Spring Framework"]
date_created: 2026-08-24
date_updated: 2026-12-02
source_count: 5
tags: [java, spring-boot, framework, backend]
skill: tech-mentor-leadership
status: stub
---

# Spring Boot

Framework Java para construção de aplicações backend, usado como estudo de caso em [[wiki/sources/como-ler-documentacao-de-uma-linguagem-de-programacao]] para demonstrar o [[wiki/concepts/padrao-de-secoes-de-documentacao-tecnica|padrão universal de seções de documentação]] (getting started, tutorials, guides, API reference).

## Estrutura da documentação oficial

- **Getting Started** — "building an app", com código de exemplo de um Hello Controller e uso de command line runner
- **Learning → Quickstart** — guia de início de projeto
- **Learning → Guides** — guias de estudo por tópico (ex.: "Building a RESTful Web Services"), com passo a passo completo
- **Projects** — sub-projetos com tutoriais próprios: Spring Integration, Spring AI, Spring Cloud, Spring Data (Spring Data JPA)

## Spring Data JPA — nomenclatura de método como query

Convenção de nomenclatura de métodos de repositório que gera a query automaticamente a partir do nome — ex.: `findDistinctByLastnameAndFirstname` gera um `SELECT DISTINCT` filtrando por sobrenome e nome, sem escrever SQL/JPQL manualmente.

## Rate Limit no Ecossistema Spring

[[wiki/entities/spring-cloud-gateway]] (RequestRateLimiter) e [[wiki/entities/bucket4j]] (token bucket na aplicação, integrável ao Spring Security).

## Key Sources

- [[wiki/sources/como-ler-documentacao-de-uma-linguagem-de-programacao]]
- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — [[wiki/entities/spring-ai]] como projeto do ecossistema usado para RAG (Spring Boot 4, Java 25)
- [[wiki/sources/migrations-flyway-spring-boot-versionamento-de-banco]] — Flyway integrado ao Spring Boot (Java 21, Spring Data JPA, Spring Web); scripts em `db/migration` rodam na subida
- [[wiki/sources/rate-limit-arquitetura-onde-aplicar-estado-compartilhado-bernardo-lobato]] — Spring Cloud Gateway e Bucket4j para rate limit
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: demo de API de clientes (Initializr, Spring Web, H2, Data JPA, Lombok, DevTools, Spring Boot 3.5.0) testada com REST Assured
