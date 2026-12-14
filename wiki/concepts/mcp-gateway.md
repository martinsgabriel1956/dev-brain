---
type: concept
title: "MCP Gateway"
aliases: ["gateway de MCP", "gateway de MCPs", "MCP router"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [mcp, gateway, seguranca, agentes, governanca]
skill: tech-mentor-ai
status: draft
---

# MCP Gateway

Camada entre o host (IDE ou chat com o agente) e os MCP servers. Em vez de cada desenvolvedor ligar a própria IDE direto em cada server com o próprio token, todos se conectam **só ao gateway**, que é o ponto de entrada único para os servers liberados ([[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]).

```
Antes:  IDE ──token──▶ Stripe MCP        Depois:  IDE ──▶ MCP Gateway ──▶ Stripe MCP
        IDE ──token──▶ Notion MCP                                     ├─▶ Notion MCP
        IDE ──?──────▶ server qualquer                                └─▶ (só os aprovados)
```

## O que resolve

- **Segredo espalhado:** sem gateway, o token do Stripe vai para cada um dos 100 devs. Com gateway, a credencial do server fica num lugar só ([[wiki/concepts/secrets-management]]).
- **Server não aprovado:** qualquer funcionário instala um server com falha conhecida. O gateway vira um marketplace interno, com só os servers liberados.

## O que faz

Intercepta os pedidos, autentica com tokens, aplica políticas da empresa, encaminha para o server certo, filtra servers, limita requisições e **filtra tools**: o Stripe pode ficar só para leitura. Um gateway por perfil aplica o [[wiki/concepts/principio-do-menor-privilegio]] (júnior: poucos apps e só leitura; sênior/tech lead: escrita). Para o cliente, é uma configuração só (URL + OAuth ou API key), reaproveitável em qualquer host que fale MCP.

## Família dos gateways

Mesmo padrão de ponto de entrada único do [[wiki/concepts/api-gateway]], em outra camada:

| Gateway | Fica entre | Controla |
|---|---|---|
| [[wiki/concepts/api-gateway]] | clientes e serviços HTTP | rota, auth, rate limit |
| [[wiki/concepts/ai-gateway-llm-router]] | aplicação e provedores de LLM | modelo, custo, fallback |
| MCP gateway | agente e MCP servers | quais servers e tools, credenciais, cotas |

**[skill: tech-mentor-ai]** A referência de MCP desenha o "MCP Gateway / Router" (auth, rate limiting, logging) na arquitetura de produção, e lembra que a autenticação fica no transporte HTTP, hoje com spec oficial de OAuth 2.1 + PKCE. Logging/auditoria das chamadas é a peça que o vídeo não mostra.

**[inferência]** Herda o risco de ponto único de falha do API gateway, e passa a concentrar todas as credenciais: comprometer o gateway compromete todos os servers.

Exemplo de produto citado: Storm MCP (patrocinador do vídeo, não avaliado). Ver também [[wiki/concepts/model-context-protocol]] e [[wiki/concepts/mcp-arquitetura]].

## Key sources

- [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]: definição, motivação (token do Stripe, server inseguro) e demo com filtro de tools.
