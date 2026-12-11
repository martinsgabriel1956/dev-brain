---
type: concept
title: "API Management"
aliases: ["gerenciamento de apis", "api management", "gestão de apis", "plataforma de api management"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [api-management, api-gateway, governanca, monetizacao, analytics, rate-limiting]
skill: tech-mentor-backend
status: stub
---

# API Management

Sistema que cuida do ciclo de uso de um conjunto de APIs: autenticação, roteamento, rate limiting, cobrança, monitoramento, analytics, políticas, alertas e segurança. Segundo a [[wiki/entities/red-hat]], o [[wiki/concepts/api-gateway]] é **uma parte** desse sistema: ele intercepta todas as requisições e as passa pelo sistema de gestão, que executa as funções ([[wiki/sources/o-que-faz-um-api-gateway-red-hat]]).

## Por que existe

As pressões que a fonte lista para quem hospeda API em escala são todas de gestão, não de roteamento ([[wiki/sources/o-que-faz-um-api-gateway-red-hat]]):

- proteger contra uso excessivo e abuso ([[wiki/concepts/rate-limiting]], [[wiki/concepts/api-key]]);
- entender como a API é usada (analytics, [[wiki/concepts/observabilidade]]);
- cobrar por API monetizada (billing, consumo em camadas). Ver [[wiki/concepts/api-economy]];
- manter um catálogo estável enquanto serviços nascem e são aposentados.

## Gateway × management

A fonte separa as duas coisas, mas não explica a fronteira. Leitura comum [skill: tech-mentor-backend]: o gateway é o data plane (aplica a política em cada requisição) e o management é o control plane, mais portal de desenvolvedor, analytics e billing. Ainda sem fonte na wiki que trate isso direto.

## Produtos citados

- Red Hat 3scale API Management e Red Hat OpenShift API Management ([[wiki/entities/red-hat]]).
- [[wiki/entities/kong]] aparece na wiki como gateway, não como plataforma de management completa.

## Key Sources

- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — gateway como parte do sistema de gerenciamento de APIs; lista de funções e de pressões de escala
