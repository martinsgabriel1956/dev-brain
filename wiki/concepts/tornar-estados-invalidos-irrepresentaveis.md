---
type: concept
title: "Tornar Estados Inválidos Irrepresentáveis"
aliases: ["make illegal states unrepresentable", "estados ilegais irrepresentáveis", "estado inválido irrepresentável", "type-driven design"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 1
tags: [programacao-funcional, sistema-de-tipos, modelagem-de-dominio, kotlin, type-safety]
skill: tech-mentor-ai
status: stub
---

# Tornar Estados Inválidos Irrepresentáveis

Princípio de modelagem com tipos: desenhar o domínio de forma que **um estado inválido não compile**, em vez de ser checado em runtime. Exemplo: um parâmetro `String` aceita "banana", vazio ou um telefone, e o erro só aparece em produção. Um tipo `Email` rejeita tudo isso na compilação. Classes cheias de campos *nullable*, em que "você não sabe quando vai ter informação ou não", são o antipadrão ([[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]). Ver [[wiki/concepts/sistema-de-tipos]].

`[external]` A formulação em inglês ("make illegal states unrepresentable") é associada a Yaron Minsky (OCaml/Jane Street) e é base do *type-driven design* em linguagens funcionais.

## Aplicado à saída de modelos de IA

O autor do vídeo lê o [[wiki/entities/jev]] como esse princípio aplicado à IA. Em vez de texto livre que precisa de parse e validação, a resposta é um valor de um tipo fechado (choice, score, sim/não), e o modelo "não tem onde escrever outra coisa". A ressalva vale aqui também: o tipo garante a forma, não que o valor esteja certo ([[wiki/concepts/zero-erro-de-schema-nao-e-correcao-semantica]], [[wiki/concepts/saida-estruturada-llm]]).

## Key Sources

- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: exemplo String vs. tipo Email; Jev como estado tipado; série de programação funcional em Kotlin do autor.
