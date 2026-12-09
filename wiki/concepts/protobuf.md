---
type: concept
title: "Protobuf"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-09
source_count: 4
tags: [protobuf]
skill: tech-mentor-backend
status: stub
---

# Protobuf

Stub criado durante sweep de lint (links quebrados) a partir de referências em 3 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/grpc]]: [[wiki/concepts/protobuf]]
- Em [[wiki/sources/schema-registry]]: [[wiki/concepts/protobuf]]
- Em [[wiki/sources/serialization-protocols]]: [[wiki/concepts/protobuf]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## `Any` como extensão de dados

A Uber usa o tipo `Any` do Protobuf para anexar contexto arbitrário a requests de uma plataforma sem inchar o modelo de dados dela; a plataforma guarda ou repassa o payload sem desserializar. Custo: alguma infraestrutura a mais em troca de tipagem mais forte; a alternativa simples seria uma string JSON ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]], [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]]).

## Key sources

- [[wiki/sources/grpc]]
- [[wiki/sources/schema-registry]]
- [[wiki/sources/serialization-protocols]]
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — `Any` como extensão de dados na DOMA
