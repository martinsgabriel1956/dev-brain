---
type: concept
title: "API Management"
aliases: ["gerenciamento de apis", "api management", "gestão de apis", "plataforma de api management"]
date_created: 2026-12-10
date_updated: 2026-12-17
source_count: 2
tags: [api-management, api-gateway, governanca, monetizacao, analytics, rate-limiting]
skill: tech-mentor-backend
status: draft
---

# API Management

Processos e ferramentas para distribuir, controlar e analisar APIs, com o controle centralizado ([[wiki/sources/o-que-e-api-management-red-hat]]). Na prática, um sistema que cuida do ciclo de uso de um conjunto de APIs: autenticação, roteamento, rate limiting, cobrança, monitoramento, analytics, políticas, alertas e segurança. Segundo a [[wiki/entities/red-hat]], o [[wiki/concepts/api-gateway]] é **uma parte** desse sistema: ele intercepta todas as requisições e as passa pelo sistema de gestão, que executa as funções ([[wiki/sources/o-que-faz-um-api-gateway-red-hat]]).

## Por que existe

As pressões que a fonte lista para quem hospeda API em escala são todas de gestão, não de roteamento ([[wiki/sources/o-que-faz-um-api-gateway-red-hat]]):

- proteger contra uso excessivo e abuso ([[wiki/concepts/rate-limiting]], [[wiki/concepts/api-key]]);
- entender como a API é usada (analytics, [[wiki/concepts/observabilidade]]);
- cobrar por API monetizada (billing, consumo em camadas). Ver [[wiki/concepts/api-economy]];
- manter um catálogo estável enquanto serviços nascem e são aposentados.

## Componentes de uma plataforma

De [[wiki/sources/o-que-e-api-management-red-hat]]. O mínimo é controle de acesso, rate limit e políticas de uso; o resto é o que a maioria das soluções acrescenta:

| Componente | Faz |
|---|---|
| [[wiki/concepts/api-gateway]] | Recebe toda chamada e aplica as políticas |
| [[wiki/concepts/portal-do-desenvolvedor]] | Documentação, SDKs, cadastro e conta de quem consome |
| Ciclo de vida | Design com especificação padrão, [[wiki/concepts/api-versioning\|versionamento]], controle de mudança, [[wiki/concepts/sunset-policy\|aposentadoria]] |
| Segurança e acesso | Autenticação, autorização, políticas; [[wiki/concepts/oauth2]] e [[wiki/concepts/openid-connect]] |
| Analytics | Quem chama o quê, quanto, com que latência e erro |
| Monetização | Contratos de uso por métrica e faixas de consumidor ([[wiki/concepts/api-economy]]) |

## Gateway × management

O gateway é um dos componentes. Leitura comum [skill: tech-mentor-backend]: ele é o data plane (aplica a política em cada requisição) e o management é o control plane, mais portal, analytics e billing. Ainda sem fonte na wiki que trate da divisão em planos.

## Perguntas antes de começar

A fonte sugere cinco, úteis como checklist: como controlar o acesso, como medir e alertar, como tratar picos, quem responde pela disponibilidade e o que fazer com uso indesejado ([[wiki/sources/o-que-e-api-management-red-hat]]). Para definir sucesso, ver [[wiki/concepts/objetivos-de-desempenho-de-api]].

`[inferência]` Com poucas APIs e só consumidores internos, gateway mais uma boa especificação OpenAPI costumam bastar. Portal, planos e billing pagam o custo quando há consumidores que você não conhece. As duas fontes são de fornecedor e não discutem esse limite.

## Produtos citados

- Red Hat 3scale API Management e Red Hat OpenShift API Management ([[wiki/entities/red-hat]]): **em fim de vida**, com datas na página da Red Hat.
- [[wiki/entities/kong]] aparece na wiki como gateway, não como plataforma de management completa.

## Key Sources

- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — gateway como parte do sistema de gerenciamento de APIs; lista de funções e de pressões de escala
- [[wiki/sources/o-que-e-api-management-red-hat]] — definição, componentes da plataforma, checklist e objetivos de desempenho
