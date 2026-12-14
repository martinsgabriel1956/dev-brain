---
type: concept
title: "Constituição de projeto (constitution.md)"
aliases: ["constitution.md", "constituição", "constitution", "princípios do projeto"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [spec-driven, guardrails, harness, spec-kit, padroes-de-projeto]
skill: tech-mentor-ai
status: stub
---

# Constituição de projeto (constitution.md)

Passo 0 do fluxo de [[wiki/concepts/spec-driven-development]] na versão do [[wiki/entities/spec-kit]]: um arquivo escrito uma vez por projeto com as regras que o agente não pode quebrar em nenhuma decisão. Todas as specs, planos e tarefas referenciam a constituição, e ela prevalece em caso de conflito (se o plano sugere MVC e a constituição diz CQRS, vale CQRS). [[wiki/sources/spec-driven-development-o-que-e-balta]]

## O que entra

Segundo [[wiki/entities/balta]], "mais importante do que o que fazer é o que não fazer": funciona como guardrails. Exemplos dados no vídeo:

- padrão de código, arquitetura e camadas;
- política de teste e cobertura mínima;
- segurança (JWT, policies e claims em vez de roles);
- tratamento de dados (data e hora sempre em UTC);
- convenção de nomes (camel case, pascal case) e de commit (Gitflow);
- estrutura de pastas.

Regra prática: entra o que afeta o projeto inteiro, quase sempre técnico. O que é de uma funcionalidade vai para o `spec.md` (o quê e por quê) e o `plan.md` (o como).

## Relação com rules de harness

É o mesmo papel das [[wiki/concepts/rules-agente|rules]] (CLAUDE.md, AGENTS.md, .cursorrules): padrões globais num arquivo à parte, que specs e tarefas referenciam em vez de repetir `[inferência]`. A diferença de uso no vídeo é que a constituição também serve de checklist na fase de análise: a IA confere se algo da constituição não chegou à spec, ao plano ou às tarefas.

## Key sources

- [[wiki/sources/spec-driven-development-o-que-e-balta]]
