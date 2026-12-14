---
type: entity
title: "Context7"
aliases: ["context 7", "Context7 MCP"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [mcp, documentacao, ferramenta-de-ia]
skill: tech-mentor-ai
status: stub
---

# Context7

MCP server que dá ao agente a documentação atualizada das bibliotecas indexadas, para que ele use funções e parâmetros da versão atual em vez de "ficar inventando coisa ou pegando coisa antiga". Duas tools: `resolve-library-id` (acha o ID da biblioteca) e `get-library-docs` (busca a documentação). Na demo, o agente chamou as duas em sequência para o Supabase ([[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]).

Ver [[wiki/concepts/model-context-protocol]] e [[wiki/concepts/tool-call]].

## Key sources

- [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]
