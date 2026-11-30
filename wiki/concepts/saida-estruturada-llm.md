---
type: concept
title: "Saída Estruturada (Structured Output)"
aliases: ["structured output", "structured outputs", "output estruturado"]
date_created: 2026-09-30
date_updated: 2026-11-30
source_count: 3
tags: [llm, saida-estruturada, json-schema, zod, pydantic, sdk]
skill: tech-mentor-ai
status: draft
---

# Saída Estruturada (Structured Output)

## TL;DR

Em vez de receber texto livre, a aplicação define o **formato exato** da resposta do modelo (schema), e valida o retorno com uma biblioteca de schema. Descrito em [[wiki/sources/claude-code-dicas-worktrees-paralelismo-rotinas-sessoes-remotas-output-estruturado]] no contexto do SDK da [[wiki/entities/anthropic]].

## Fluxo descrito

1. Definir o schema com **Zod** (TypeScript) ou **Pydantic** (Python), por exemplo um `feature plan` com `feature name`, `summary`, `steps`.
2. Converter para **JSON Schema** e enviá-lo na request.
3. O modelo responde nesse formato.
4. Validar a resposta com a mesma biblioteca.

## Quando faz sentido

- **Sim:** aplicações e backends que consomem a resposta programaticamente, como orquestradores de agentes ou decomposição de tarefas complexas.
- **Pouco útil:** uso interativo local do [[wiki/entities/claude-code]] (opinião do autor).

## Complemento [skill: tech-mentor-ai]

A skill trata o tema em `references/ai/structured-outputs-function-calling.md`: o problema é que o formato livre varia entre chamadas e quebra o parsing; Pydantic/Zod fazem o papel de contrato tipado. Relaciona-se com function calling (ver [[wiki/concepts/tool-call]]) e com geração restrita por gramática. Não é afirmação da fonte.

## Contraponto: LLM Também Garante Formato

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], o argumento é que LLMs devolvem texto livre ("Claro! A resposta é spam") e exigem parse e retry. `[skill: tech-mentor-ai]` Isso está exagerado: structured outputs e constrained decoding garantem o formato com LLMs (o engine mascara os tokens inválidos). A vantagem distintiva de um modelo tipado como o [[wiki/entities/jev]] está na probabilidade calibrada, na latência e no custo.

## Key Sources

- [[wiki/sources/claude-code-dicas-worktrees-paralelismo-rotinas-sessoes-remotas-output-estruturado]]

- [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]] — alternativa: [[wiki/concepts/system-one-model]] devolve tipos nativos com confiança; ver [[wiki/concepts/zero-erro-de-schema-nao-e-correcao-semantica]]
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: crítica ao 'LLM devolve texto livre': structured outputs resolvem formato
