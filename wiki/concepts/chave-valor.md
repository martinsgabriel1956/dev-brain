---
type: concept
title: "Armazenamento Chave-Valor"
aliases: ["key-value","key value store","kv store"]
date_created: 2026-10-05
date_updated: 2026-11-30
source_count: 2
tags: [banco-de-dados, nosql, redis, memcached, cache, sessao]
skill: tech-mentor-data
status: draft
---

# Armazenamento Chave-Valor

Uma **chave identifica um valor**; a busca é só pela chave, sem relacionamento nem consulta sofisticada. Em troca, acesso extremamente rápido (muitas implementações guardam tudo em memória: [[wiki/concepts/redis]], Memcached, ver [[wiki/concepts/banco-in-memory]]). Ver [[wiki/sources/cinco-tipos-de-armazenamento-de-dados-qual-usar-codigo-fonte-tv]].

## Quando serve

Dado consultado milhares/milhões de vezes, sem relações complexas, e que **pode expirar ou ser reconstruído**:
- sessão do usuário (`sessão 123` → quem é) — [[wiki/concepts/session-management]]
- código de verificação com validade de ~10 min
- contador de limite de requisições — [[wiki/concepts/rate-limiting]]
- cache de consulta pesada (home com os mais acessados) — [[wiki/concepts/cache]]
- carrinho temporário, "com cuidados"

Não serve como **única** casa de dado importante: ver [[wiki/concepts/fonte-de-verdade-vs-copia-derivada]]. Em microsserviços/escala, ver também [[wiki/concepts/cache-aside]], [[wiki/concepts/cache-invalidation]].

## Encurtador de URL Como Caso Canônico

O [[wiki/concepts/encurtador-de-url]] é chave-valor puro: o código curto é a chave e a URL longa o valor. Em [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]], as opções de banco listadas (MongoDB, Redis, DynamoDB) vêm direto dessa forma de acesso.

## Key Sources

- [[wiki/sources/cinco-tipos-de-armazenamento-de-dados-qual-usar-codigo-fonte-tv]]
- [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]: encurtador: código curto → URL longa
