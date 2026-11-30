---
type: concept
title: "Encurtador de URL"
aliases: ["URL shortener", "encurtador de URLs", "bit.ly clone", "url curta"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 3
tags: [system-design, encurtador-de-url, chave-valor, entrevista-system-design]
skill: tech-mentor-system-design
status: stub
---

# Encurtador de URL

Sistema que mapeia uma URL longa para um código curto (`dominio.com/abc123`) e redireciona quem acessa o código. É o caso clássico de system design: parece trivial, mas força decisões de geração de ID, persistência, cache e redirect. Esta página junta as três fontes da wiki sobre o caso.

## As duas operações

1. **Criar:** recebe a URL longa, gera um ID único e grava o par ID → URL.
2. **Redirecionar:** recebe o ID, busca a URL e responde com redirect (ou 404).

O acesso é puramente por chave, o que leva naturalmente a [[wiki/concepts/hashmap]] e daí a um banco [[wiki/concepts/chave-valor]] persistido ([[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]).

## Três níveis de tratamento na wiki

| Fonte | Nível | Contribuição |
|---|---|---|
| [[wiki/sources/como-projetar-sistemas-encurtador-de-urls-passo-a-passo]] | Processo | Framework de 7 passos; requisitos antes de tecnologia |
| [[wiki/sources/case-url-shortener]] | Decisões de escala | [[wiki/concepts/snowflake-id]], [[wiki/concepts/http-redirect-301-302\|301 vs. 302]], cache em camadas, analytics assíncrono |
| [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]] | Implementação de MVP | Intuição hashmap → chave-valor; MongoDB/DynamoDB; Express + Mongoose; arquitetura serverless para escalar |

## Decisões que se repetem

- **Geração de ID:** a escolha vai de aleatório (risco de colisão, exige `unique` e retry) a sequencial + Base62 (previsível) e a Snowflake + Base62 (distribuído).
- **Persistência:** chave-valor (DynamoDB, MongoDB, Redis) ou relacional. Com leitura:escrita de 100:1, o cache decide mais do que o banco `[skill: tech-mentor-system-design]`.
- **Redirect:** 302 preserva analytics; 301 alivia o servidor.
- **Proteção:** validação da URL de entrada, rate limit e WAF, porque links curtos são vetor de abuso.

## Key Sources

- [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]
- [[wiki/sources/case-url-shortener]]
- [[wiki/sources/como-projetar-sistemas-encurtador-de-urls-passo-a-passo]]
