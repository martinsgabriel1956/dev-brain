---
type: concept
title: "Api Versioning"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-17
source_count: 5
tags: [api-versioning]
skill: tech-mentor-backend
status: stub
---

# Api Versioning

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/api-contracts-versioning]]: [[wiki/concepts/api-versioning]]
- Em [[wiki/sources/rest-openapi]]: [[wiki/concepts/api-versioning]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Analogia: Semver de Prompt

Aplicar major/minor/correção a prompts ([[wiki/concepts/versionamento-semantico-de-prompt]], [[wiki/sources/versionamento-de-prompts-reprodutibilidade-rollback-metadados-golden-dataset]]) lembra o versionamento de API, com a diferença de que não há contrato formal que garanta a compatibilidade.

## Parte do ciclo de vida da API

[[wiki/sources/o-que-e-api-management-red-hat]] põe o versionamento entre as funções de gestão do ciclo de vida, junto de design com especificação padrão, controle de mudança e acompanhamento de uso, do projeto à aposentadoria ([[wiki/concepts/api-management]], [[wiki/concepts/sunset-policy]]). Medir o uso por versão é o que permite desligar a antiga com segurança.

## Key sources

- [[wiki/sources/api-contracts-versioning]]
- [[wiki/sources/rest-openapi]]
- [[wiki/sources/versionamento-de-prompts-reprodutibilidade-rollback-metadados-golden-dataset]] — semver aplicado a prompts (analogia)
- [[wiki/sources/arquitetura-orientada-a-eventos-luiz-gago-faria-otavio-santana-eduardo-macris]] — fim de vida (EOL) com prazo respeitado é condição para versões paralelas de eventos/APIs funcionarem ([[wiki/concepts/evento-enxuto-vs-evento-gordo]])
- [[wiki/sources/o-que-e-api-management-red-hat]] — versionamento como função da gestão do ciclo de vida
