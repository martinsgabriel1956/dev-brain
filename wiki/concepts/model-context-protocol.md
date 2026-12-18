---
type: concept
title: "Model Context Protocol (MCP)"
aliases: ["MCP", "model context protocol", "protocol mcp"]
date_created: 2026-06-02
date_updated: 2026-12-17
source_count: 13
tags: [mcp, model-context-protocol, tools, harness, json-rpc, anthropic]
skill: tech-mentor-ai
status: stable
---

# Model Context Protocol (MCP)

## TL;DR

Protocolo aberto criado pela Anthropic para padronizar como LLMs se conectam a ferramentas, dados e serviços externos. Funciona como "USB-C para integrações de IA": define um contrato único que qualquer host (Claude Code, Cursor, VS Code) e qualquer servidor (banco de dados, APIs, filesystems) pode implementar.

## Problema que Resolve

Antes do MCP, cada integração de LLM era proprietária — tool calling do OpenAI, plugins do ChatGPT, function calling do Gemini. Não havia maneira de agrupar múltiplas tools em um único ponto de integração reutilizável entre diferentes clientes.

## Três Primitivas

| Primitiva | Descrição | Exemplo |
|-----------|-----------|---------|
| **Tools** | Funções que o LLM pode invocar | `run_query`, `create_issue` |
| **Resources** | Dados que o LLM pode ler | arquivos, registros de banco |
| **Prompts** | Templates reutilizáveis com argumentos | prompt de revisão de PR |

## Arquitetura

Ver [[wiki/concepts/mcp-arquitetura]] para detalhes sobre host, client e server.

## MCP vs Skills

Com o surgimento das [[wiki/concepts/skills-agente|Skills]] como mecanismo alternativo de extensão de comportamento, o MCP passou a ter "concorrência". A distinção prática:

- **MCP**: expõe ferramentas externas (banco de dados, APIs, sistemas) ao LLM
- **Skills**: encapsula comportamentos e workflows do próprio harness

Exemplo concreto dessa distinção fora do ecossistema Claude: o assistente de IA embutido no Grafana Cloud usa MCP-like access a Prometheus/Loki/Tempo para os dados em si, mas oferece separadamente uma configuração de "skills" — contexto adicional ensinando o que colunas/campos específicos de uma fonte de dados significam, quando essa fonte é pouco padronizada. Não verificado se "skills" nesse produto é tecnicamente análogo às [[wiki/concepts/skills-agente|Skills]] do harness Claude ou apenas terminologia própria do produto.

## Transporte: STDIO vs. Streamable HTTP, SSE Depreciado

Uso local comum de MCP roda sobre **STDIO**. Escalar MCP dentro de uma empresa — servindo múltiplos clientes e buscando dados de diversos lugares — exige migrar para **streamable HTTP** como meio de transporte. **SSE (Server-Sent Events) está depreciado** dentro do ecossistema MCP. Ver [[wiki/concepts/agent-to-agent-protocol]] para o protocolo complementar de comunicação entre agentes (não entre agente e tool/dado).

## Decisão: MCP vs CLI

Ver [[wiki/concepts/cli-vs-mcp]].

## Mudança de Spec (2026): Core Passa a Ser Stateless

Segundo [[wiki/sources/mcp-stateless-fim-do-handshake-server-discover-lucas-montano]], a Anthropic mudou a especificação core do MCP de stateful/bidirecional para **stateless**: o handshake que mantinha sessão entre client e server acaba, um método `server discover` (obrigatório no servidor) substitui parte desse papel, e estado entre chamadas passa a ser um handle opaco assinado pelo servidor e reenviado como argumento comum — não mais mantido pela sessão de transporte. Ver detalhamento em [[wiki/concepts/mcp-stateless-server-discover]]. Fonte de segunda mão (vídeo, não spec oficial) — tratar como não totalmente confirmado até cruzar com `modelcontextprotocol.io`.

## Tendência de Mercado

A tendência é que empresas como Salesforce passem a oferecer MCPs como interface principal para seus produtos, no lugar de (ou complementando) APIs REST tradicionais.

## Caso de uso: observabilidade

MCPs de domínio (Tools que expõem um backend inteiro, não uma função isolada) permitem que um agente correlacione dados sem que o humano escreva a query manualmente — ex. um MCP de Grafana expondo Prometheus/Loki/Tempo para investigação de incidentes. Ver [[wiki/concepts/investigacao-de-incidentes-com-ia-e-mcp]].

## MCP no De-Para

MCPs aparecem como parte da capacidade "lembrar e acessar novos conhecimentos" ao lado de arquivos de memória e web search.

## MCPs de Busca Web na Caça de Vagas

[[wiki/sources/novos-cargos-ia-e-hunting-de-vagas-fora-do-linkedin]] cita os MCPs de busca web do Google como apoio a um agente que roda as queries de vagas ([[wiki/concepts/busca-de-vagas-direto-no-ats]]); menção breve, sem detalhe.

## MCP Remoto, Skill Local

[[wiki/sources/fluxo-completo-feature-com-ia-design-doc-worktrees-valdemar-neto]] resume: MCP é para o conhecimento que está em outro lugar, skill é local e tática. Vale como regra de bolso, mas MCP também roda localmente sobre STDIO, como registrado acima. O exemplo usa só dois servidores, Atlassian e Context7, "para não confundir ninguém".

## Da conexão direta ao gateway

Vídeo introdutório explica o MCP pela analogia com o HTTP (mesmo protocolo, qualquer host fala com qualquer server) e mostra o próximo passo em empresa: em vez de cada IDE ligar direto em cada server com o próprio token, um [[wiki/concepts/mcp-gateway]] centraliza credenciais, servers aprovados e filtro de tools. O vídeo só cobre a primitiva tools. [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]

## MCP e a escolha do fornecedor

[[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] inclui o MCP na infraestrutura que permite a um agente trocar de serviço. O protocolo padroniza a **conexão**, o que barateia a troca, mas não diz qual servidor é melhor. O modelo decide pela descrição das tools, e editar a descrição já bastou para multiplicar o uso por mais de 10 `[external]` ([Faghih et al., 2025](https://arxiv.org/abs/2505.18135)). Ver [[wiki/concepts/agente-como-cliente-de-software]].

## Key Sources

- [[wiki/sources/fluxo-completo-feature-com-ia-design-doc-worktrees-valdemar-neto]] — MCP para o remoto; uso de só dois servidores
- [[wiki/sources/novos-cargos-ia-e-hunting-de-vagas-fora-do-linkedin]] — menção a MCP de busca web para agente de vagas

- [[wiki/sources/pilares-desenvolvimento-com-ia-contrato-de-revisao-waves]] — MCPs 'na quantidade adequada': inicializar muitos servidores ocupa a janela de contexto
- [[wiki/sources/mcp]]
- [[wiki/sources/formacao-ia-devs-aula-01-mcp-parte1]]
- [[wiki/sources/formacao-ia-devs-aula-02-mcp-parte2]]
- [[wiki/sources/observabilidade-ponta-a-ponta-opentelemetry-ia-amsterdam]] — Grafana MCP como exemplo de MCP de domínio para observabilidade
- [[wiki/sources/monitoramento-aplicacoes-ia-grafana-cloud-opentelemetry]] — configuração de "skills" no assistente do Grafana Cloud como exemplo prático da distinção MCP vs Skills fora do ecossistema Claude
- [[wiki/sources/8-pontos-arquitetura-de-software-na-era-da-ia]] — migração de STDIO para streamable HTTP como requisito de escala e SSE como transporte depreciado
- [[wiki/sources/mcp-stateless-fim-do-handshake-server-discover-lucas-montano]] — mudança de spec (2026) removendo handshake/sessão stateful do core do protocolo; método `server discover`; cross-call state via handle assinado pelo servidor
- [[wiki/sources/harness-engineering-dicionario-do-programador-guias-sensores]] — MCP como memória/conhecimento

## Key sources (adição 2026-12-14)

- [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]: introdução + MCP gateway (conteúdo patrocinado pela Storm MCP)
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: MCP como encanamento da economia de agentes
