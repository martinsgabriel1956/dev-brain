---
type: concept
title: "Documentação de API com Swagger/Scalar"
aliases: ["swagger", "scalar", "api reference", "openapi portfolio"]
date_created: 2026-04-25
date_updated: 2026-12-17
source_count: 4
tags: [documentacao, swagger, scalar, openapi, api, portfolio]
skill: tech-mentor-leadership
status: stub
---

# Documentação de API com Swagger/Scalar

Gerar documentação de API automaticamente é um diferencial raro: aproximadamente 1 em 10 devs se preocupa com isso em projetos de portfólio.

## O que é

- **Swagger/OpenAPI**: especificação que descreve todas as rotas, métodos, parâmetros e respostas da API
- **Scalar**: interface open source de visualização mais moderna que o Swagger UI padrão

## O mínimo para portfólio

Uma rota `/docs` que exibe a API reference completa:
- Todas as rotas disponíveis
- Métodos HTTP (GET, POST, PUT, DELETE)
- Parâmetros e schemas de request/response
- Possibilidade de testar as rotas direto na interface

Não precisa de diagramas ou documentação narrativa — API reference é suficiente.

## Por que diferencia

Demonstra que o candidato pensa em quem vai consumir a API, não só em quem vai implementar. É visível imediatamente ao abrir o projeto.

## Relações

- [[portfolio-backend-junior]]
- [[acoplamento]] — API bem documentada define contratos explícitos entre camadas
- [[spec-driven-development]] — OpenAPI/Swagger como artefato de spec de boundary REST, ao lado de `.proto` (gRPC) e schema (GraphQL)
- [[wiki/concepts/javadoc-api-reference]] — mesmo papel (referência exaustiva de métodos/parâmetros/retornos), aplicado a bibliotecas/linguagens em vez de APIs HTTP

## Dentro de um portal

Documentação é o núcleo do [[wiki/concepts/portal-do-desenvolvedor]], que soma cadastro, credenciais, exemplos e SDKs ([[wiki/sources/o-que-e-api-management-red-hat]]). A rota `/docs` desta página é a versão mínima da mesma ideia.

## Key sources

- [[wiki/sources/diferenciais-portfolio-backend-junior]]
- [[wiki/sources/tdd-sdd-bdd-era-ia]]
- [[wiki/sources/como-ler-documentacao-de-uma-linguagem-de-programacao]] — API reference generalizada para o contexto de linguagem/framework (JavaDoc)
- [[wiki/sources/o-que-e-api-management-red-hat]] — documentação como parte do portal do desenvolvedor
