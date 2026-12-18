---
type: concept
title: "Sunset Policy"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-17
source_count: 3
tags: [sunset-policy]
skill: tech-mentor-backend
status: stub
---

# Sunset Policy

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/api-contracts-versioning]]: [[wiki/concepts/sunset-policy]]
- Em [[wiki/sources/rest-openapi]]: [[wiki/concepts/sunset-policy]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Aposentar faz parte da gestão

[[wiki/sources/o-que-e-api-management-red-hat]] inclui a aposentadoria no ciclo de vida que a plataforma deve cobrir. `[external]` A OWASP mostra o custo de não fazer: versão antiga, sem correção e sem plano de desligamento vira porta de entrada ([API9:2023](https://github.com/OWASP/API-Security/blob/master/editions/2023/en/0xa9-improper-inventory-management.md)). Para avisar por HTTP existem os cabeçalhos `Deprecation` ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) e `Sunset` ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)).

Exemplo do próprio ramo: a Red Hat publicou datas de fim, fases de suporte e alternativas para o 3scale ([[wiki/entities/red-hat]]).

## Key sources

- [[wiki/sources/api-contracts-versioning]]
- [[wiki/sources/rest-openapi]]
- [[wiki/sources/o-que-e-api-management-red-hat]] — aposentadoria como última fase do ciclo de vida
