---
type: entity
title: "REST Assured"
aliases: ["RestAssured", "rest-assured", "io.rest-assured"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
tags: [java, testes, api-rest, biblioteca, testes-de-integracao]
skill: tech-mentor-leadership
status: stub
---

# REST Assured

Biblioteca Java open source (também usável de Groovy e Kotlin) para testar APIs REST com uma DSL `given().when().then()`: monta a requisição (content type, body), chama o endpoint e verifica status code e campos do corpo com matchers do Hamcrest [external: https://rest-assured.io/]. Entra no projeto como dependência de teste no Maven ou como `testImplementation` no Gradle.

## Uso na wiki

Em [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]], [[wiki/entities/matheus-leandro-ferreira]] testa uma API de clientes em [[wiki/entities/spring-boot]] (`@SpringBootTest`, H2). O teste de POST espera 201 e `id` não nulo; o de GET espera 200 e lista com 1 ou mais itens. A ideia é rodar esses testes antes de cada deploy para pegar uma mudança que quebre quem consome a API ([[wiki/concepts/backward-compatibility]]). Como a aplicação sobe inteira, é um teste de API ou de integração, não unitário ([[wiki/concepts/piramide-de-testes]]).

## Key Sources

- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: demo de testes de API com Spring Boot
