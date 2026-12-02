---
type: concept
title: "Backward Compatibility"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-02
source_count: 5
tags: [backward-compatibility]
skill: tech-mentor-testing
status: stub
---

# Backward Compatibility

Stub criado durante sweep de lint (links quebrados) a partir de referências em 4 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/consumer-driven-contracts-martin-fowler]]: Existe uma inconsistência estrutural pré-existente na wiki: `wiki/sources/tolerant-reader.md` é o único lugar que cobre o Robustness Principle/Postel's Law (via [[wiki/entities/martin-fowler|Tolerant Reader]] de Fowler), mas está tipado como `source`, não tem uma página de `concept` correspondente, e vários dos links que ele usa (`[[wiki/concepts/robustness-principle]]`, `[[wiki/concepts/expand-contract]]`,
- Em [[wiki/sources/expand-contract]]: [[wiki/concepts/backward-compatibility]]
- Em [[wiki/sources/schema-registry]]: [[wiki/concepts/backward-compatibility]]
- Em [[wiki/sources/tolerant-reader]]: [[wiki/concepts/backward-compatibility]]

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Teste de API como rede de segurança contra quebra de contrato

Na demo de [[wiki/entities/matheus-leandro-ferreira]], os testes de API rodam antes do deploy. Se um colega acrescentar uma camada de serviço ou mudar a resposta do endpoint e os testes falharem, quem mudou é chamado "para que a compatibilidade entre versões não seja um problema" para quem integra com o back-end.

## Key sources

- [[wiki/sources/consumer-driven-contracts-martin-fowler]]
- [[wiki/sources/expand-contract]]
- [[wiki/sources/schema-registry]]
- [[wiki/sources/tolerant-reader]]
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: testes REST Assured antes do deploy para não quebrar integrador
