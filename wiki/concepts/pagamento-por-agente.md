---
type: concept
title: "Pagamento por Agente"
aliases: ["agentic payments", "agentic commerce", "comércio agêntico", "mandato de agente"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [agentes-ia, pagamentos, identidade-de-agente, seguranca, autorizacao]
skill: tech-mentor-ai
status: draft
---

# Pagamento por Agente

Um agente de IA paga ou compra em nome de uma pessoa ou empresa. O problema central não é mover o dinheiro, é **provar que alguém autorizou aquilo e limitar o estrago** quando o agente erra ou é comprometido.

## As perguntas [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]

Em nome de quem o agente age? Quanto pode gastar? Pode aceitar contrato? Que dados acessa? Como separá-lo de um crawler? Quem recebe o reembolso? O post não responde; o resto desta página vem de documentação e da skill.

## Três coisas que se confundem

| Camada | Pergunta | Exemplo |
|---|---|---|
| Identidade | Que software é este, e quem o opera? | Web Bot Auth: requisição assinada com Ed25519 e chave pública em diretório conhecido ([docs](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/)) `[external]` |
| Delegação | Quem autorizou, e até onde? | Mandato assinado com teto, validade e escopo (AP2) [skill: tech-mentor-ai] |
| Liquidação | Como o dinheiro anda? | [[wiki/concepts/http-402-payment-required]], token de cartão, stablecoin |

Resolver uma não resolve as outras: saber que o robô é de determinada empresa não prova que o usuário aprovou a compra. É a velha distinção de [[wiki/concepts/autenticacao-e-autorizacao]].

## Controles

[skill: tech-mentor-ai, `references/ai/agentic-commerce-payments.md`]

- **Mandato estreito:** valor máximo, fornecedor, janela e nonce contra reuso. Recusar "compre o que precisar".
- **Limite no servidor**, não no prompt. Mesmo princípio de [[wiki/concepts/agent-containment]].
- **Confirmação humana** acima de um valor ([[wiki/concepts/human-in-the-loop]]). A Shopify ainda pede que o comprador confirme o total ou pague na página da loja ([docs](https://shopify.dev/docs/agents)) `[external]`.
- **Idempotência** no fechamento, porque o agente repete chamadas ([[wiki/concepts/idempotencia]]).
- **Agente sem o número do cartão:** usa token com escopo.
- **Trilha de auditoria** ligando cada gasto ao mandato.

Ameaça típica: uma página instrui o agente a comprar outra coisa ([[wiki/concepts/prompt-injection]]).

## Estado dos protocolos

AP2, ACP, UCP, x402 e MPP disputam pedaços diferentes do problema e mudam rápido. A skill recomenda não apostar em um só e isolar cada um atrás de um adaptador.

## Key Sources

- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] — as perguntas em aberto e a infraestrutura citada
