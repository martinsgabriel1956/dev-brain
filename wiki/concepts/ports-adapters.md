---
type: concept
title: "Ports Adapters"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-10
source_count: 7
tags: [ports-adapters]
skill: tech-mentor-backend
status: stub
---

# Ports Adapters

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/clean-architecture]]: [[wiki/concepts/ports-adapters]]
- Em [[wiki/sources/hexagonal-architecture]]: [[wiki/concepts/ports-adapters]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Ports em UseCases, adapters em external (aula 16 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]], a interface `UserRepository` fica no diretório `Ports` de `UseCases`, e `MongoDB UserRepository` e `MongoDB NoteRepository` são adapters na camada `external` que a implementam.

## Use Case Output Port (Martin, 2012)

O post original da Clean Architecture usa o termo *Use Case Output Port* para a interface que o use case chama e o presenter implementa ([[wiki/sources/the-clean-architecture-uncle-bob]]).

## Key sources

- [[wiki/sources/clean-architecture]]
- [[wiki/sources/hexagonal-architecture]]

## Key sources (adição 2026-10-05)

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]] — Classes de infraestrutura atrás de interface, fora do método de negócio, é a mesma ideia aplicada ao teste unitário ([[wiki/concepts/acoplamento-que-impede-teste-unitario]], [[wiki/concepts/acoplamento-desejavel-vs-indesejavel]]).

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — interface de pagamento implementada por adapters (PicPay/Itaú) para a cobrança não depender do provedor.
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: UI e banco como plugins das regras de negócio, pela inversão de dependência
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: ports e adapters no projeto DeWisePad
- [[wiki/sources/the-clean-architecture-uncle-bob]] — Use Case Output Port no post original
