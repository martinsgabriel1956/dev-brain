---
type: concept
title: "Custo de Troca"
aliases: ["switching cost", "switching costs", "custo de mudança de fornecedor"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [saas, modelo-de-negocio, lock-in, produto, estrategia]
skill: tech-mentor-ai
status: draft
---

# Custo de Troca

Tudo o que o cliente perde ou gasta para sair de um fornecedor: dinheiro, tempo, dados, reaprendizado e risco. Quanto maior, mais tempo ele fica, mesmo com alternativa melhor. O lock-in é o resultado de um custo de troca alto; ver [[wiki/concepts/vendor-lock-in-cloud]] e [[wiki/concepts/lock-in-vendor-ia]].

## De onde vem, e o que um agente remove

O post de [[wiki/entities/max-lorian]] argumenta que boa parte da lealdade em SaaS é cansaço do cliente, e que agentes tiram esse atrito porque comparam e trocam a cada uso [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]. A separação por tipo é da wiki (inferência):

| Origem do custo | O agente reduz? |
|---|---|
| Hábito, interface aprendida, preguiça de pesquisar | Sim |
| Comparar preço e ler documentação | Sim |
| Integração técnica | Em parte, se houver protocolo comum como [[wiki/concepts/model-context-protocol\|MCP]] |
| Dados e histórico guardados no fornecedor | Pouco |
| Contrato, conformidade, homologação | Não |

## O custo não some, muda de lugar

Se o agente alterna fornecedores por baixo, o cliente passa a depender do agente: memória, permissões e integrações acumuladas nele viram o novo custo de troca. Por isso a disputa por plataformas de agentes [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]; ver [[wiki/concepts/lock-in-vendor-ia]].

## Para quem constrói

- Como cliente: isolar o fornecedor atrás de uma interface própria mantém o custo baixo. Um [[wiki/concepts/ai-gateway-llm-router]] faz isso para modelos.
- Como fornecedor: retenção por atrito é frágil se o atrito some; sobra preço, qualidade medida e dado que só você tem.

## Key Sources

- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] — agentes como redutores de custo de troca em SaaS
