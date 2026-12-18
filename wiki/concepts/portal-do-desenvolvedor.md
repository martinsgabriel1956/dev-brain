---
type: concept
title: "Portal do Desenvolvedor"
aliases: ["developer portal", "dev portal", "portal de APIs", "catálogo de APIs"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [api-management, developer-portal, documentacao, developer-experience, self-service]
skill: tech-mentor-backend
status: draft
---

# Portal do Desenvolvedor

Site de autoatendimento em que quem vai consumir uma API encontra documentação, exemplos de código e SDKs, cria a conta e administra o acesso. É um dos componentes de uma plataforma de [[wiki/concepts/api-management]] ([[wiki/sources/o-que-e-api-management-red-hat]]).

## O que costuma ter

| Item | Fonte |
|---|---|
| Documentação, exemplos, SDKs, cadastro e conta | [[wiki/sources/o-que-e-api-management-red-hat]] |
| Console interativo, gestão de API keys, painel de uso e cobrança, changelog, status page, suporte | [skill: tech-mentor-backend] |
| Começar em menos de 5 minutos, como meta | [skill: tech-mentor-backend] |

A base técnica é a especificação da API: com OpenAPI, documentação e SDK podem ser gerados ([[wiki/concepts/documentacao-api-swagger]]).

## Por que importa

- **Para fora:** decide a adoção. É o produto que o cliente vê antes da API ([[wiki/concepts/api-economy]]).
- **Para dentro:** evita que cada time pergunte ao outro qual serviço existe e como chamar. É a mesma lógica de autoatendimento da [[wiki/concepts/plataforma-como-produto]].
- **Para a segurança:** um inventário com versão, dono e ambiente de cada API combate as APIs esquecidas, risco que a OWASP lista como API9:2023, gestão inadequada de inventário `[external]` ([texto](https://github.com/OWASP/API-Security/blob/master/editions/2023/en/0xa9-improper-inventory-management.md)).

## Não confundir

- **Com [[wiki/concepts/service-discovery]]:** o portal é para pessoas, antes de integrar. Service discovery é para software, em tempo de execução. A fonte mistura os dois.
- **Com portal interno de plataforma** (tipo Backstage): aquele cataloga serviços, times e infraestrutura; este, APIs e seus consumidores. Há sobreposição `[inferência]`.

## Key Sources

- [[wiki/sources/o-que-e-api-management-red-hat]] — portal como componente da plataforma: documentação, exemplos, SDKs e cadastro
