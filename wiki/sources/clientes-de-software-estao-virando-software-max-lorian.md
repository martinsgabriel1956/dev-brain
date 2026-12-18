---
type: source
title: "Empresas de software têm um problema novo: seus clientes estão virando software (Max Lorian)"
aliases: ["Software Companies Have a New Problem: Their Customers Are Becoming Software", "When AI Agents Start Choosing Software"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/clientes-de-software-estao-virando-software-max-lorian.md
source_url: "https://medium.com/@the.coding.front/software-companies-have-a-new-problem-their-customers-are-becoming-software-61df48f5ef09"
author: "Max Lorian ('Maxime')"
date_published: 2026-09-22
date_ingested: 2026-12-17
source_count: 0
tags: [agentes-ia, saas, precificacao, custo-de-troca, mcp, pagamentos, http-402, identidade-de-agente, mercado-de-ia]
skill: tech-mentor-ai
status: stable
---

# Empresas de software têm um problema novo: seus clientes estão virando software (Max Lorian)

## TL;DR

Ensaio de opinião de [[wiki/entities/max-lorian]]: quem descobre, compara e opera um software começa a ser um agente, não uma pessoa ([[wiki/concepts/agente-como-cliente-de-software]]). Um agente não tem hábito nem preguiça de migrar, então parte do [[wiki/concepts/custo-de-troca]] que sustenta o SaaS some, a disputa passa do produto para a tarefa, e o valor vai para quem controla o agente. Em troca, a web precisa de [[wiki/concepts/pagamento-por-agente|identidade, permissão e pagamento]] para máquinas. O post não traz link nem dado de adoção. A infraestrutura citada existe, mas é mais incipiente do que o texto sugere, e pesquisas contradizem a ideia de que máquinas são mais difíceis de enganar.

## Key Claims

- **O cliente que escolhe e opera está virando software; quem paga continua sendo gente.** → [[wiki/concepts/agente-como-cliente-de-software]]
  *Evidence:* MCP ([[wiki/entities/anthropic]]), comércio por agentes ([[wiki/entities/shopify]]), Machine Payments Protocol ([[wiki/entities/stripe]]), identificação e cobrança de robôs ([[wiki/entities/cloudflare]]). Mostra oferta de infraestrutura, não demanda. *Confiança:* média.
- **O agente quer capacidade, preço, confiança, autenticação, limites e forma de chamada; landing page não pesa.** → [[wiki/concepts/api-economy]], [[wiki/concepts/model-context-protocol]]
  *Evidence:* exemplo hipotético (serviço de PDF). *Confiança:* média; ver a conferência abaixo.
- **Agentes removem parte do custo de troca, porque escolhem a cada uso, não uma vez.** → [[wiki/concepts/custo-de-troca]], [[wiki/concepts/vendor-lock-in-cloud]]
  *Evidence:* argumento, sem caso real. Os "18% mais barato" são ilustração, não dado. *Confiança:* média-baixa.
- **O valor sobe para quem decide o fornecedor; os serviços embaixo viram insumo.** → [[wiki/concepts/camada-de-aplicacao-vs-modelo]]
  *Evidence:* analogia com nuvem, processadores de pagamento e Twilio. *Confiança:* média.
- **Preço legível por máquina enfraquece o teatro de planos e favorece a cobrança por uso.** → [[wiki/concepts/ancoragem-de-preco]], [[wiki/concepts/era-agentica]]
  *Evidence:* o próprio autor apresenta como suspeita. *Confiança:* média-baixa.
- **Faltam respostas sobre em nome de quem o agente age, quanto pode gastar e quem responde pelo erro.** → [[wiki/concepts/pagamento-por-agente]], [[wiki/concepts/principio-do-menor-privilegio]]
  *Evidence:* lista de perguntas em aberto. *Confiança:* alta.
- **O HTTP 402 ganhou uso no Pay Per Crawl.** → [[wiki/concepts/http-402-payment-required]]
  *Confiança:* alta, conferido.

## Entities

[[wiki/entities/max-lorian]] · [[wiki/entities/anthropic]] · [[wiki/entities/shopify]] · [[wiki/entities/stripe]] · [[wiki/entities/cloudflare]] · Twilio (sem página)

## Concepts

[[wiki/concepts/agente-como-cliente-de-software]] · [[wiki/concepts/custo-de-troca]] · [[wiki/concepts/pagamento-por-agente]] · [[wiki/concepts/http-402-payment-required]] · [[wiki/concepts/api-economy]] · [[wiki/concepts/model-context-protocol]] · [[wiki/concepts/ancoragem-de-preco]] · [[wiki/concepts/camada-de-aplicacao-vs-modelo]] · [[wiki/concepts/vendor-lock-in-cloud]] · [[wiki/concepts/era-agentica]] · [[wiki/concepts/bot-detection]] · [[wiki/concepts/http-status-code]] · [[wiki/concepts/principio-do-menor-privilegio]] · [[wiki/concepts/human-in-the-loop]] · [[wiki/concepts/idempotencia]]

## Conferência com fontes primárias `[external]`

Consultadas em 2026-12-17:

| O post diz | O que a documentação mostra |
|---|---|
| Cloudflare usa 402 no Pay Per Crawl | Confirmado, mas em *closed beta* ([docs](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/)). O produto cobra **crawlers por conteúdo**; o uso por agentes é descrito como futuro ([blog, 01/07/2025](https://blog.cloudflare.com/introducing-pay-per-crawl/)) |
| Cloudflare identifica agentes com assinatura criptográfica | Confirmado: [Web Bot Auth](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/), assinatura de mensagens HTTP com Ed25519. Identifica **quem opera** o robô; a página não fala em identificar o usuário representado. A pergunta "em nome de quem?" segue aberta |
| Stripe tem um Machine Payments Protocol | Confirmado: protocolo aberto feito com a Tempo, também sobre HTTP 402 ([docs](https://docs.stripe.com/payments/machine/mpp)). O post não faz essa ligação com o 402 |
| Shopify deixa agentes descobrirem produtos e passarem pelo checkout | Confirmado, com ressalva: no fluxo recomendado o comprador ainda **confirma o total** ou paga na página da loja ([docs](https://shopify.dev/docs/agents)) |
| O 402 "achou um trabalho" | Na prática, sim. Na norma, continua "reserved for future use" ([RFC 9110, 15.5.3](https://www.rfc-editor.org/rfc/rfc9110.html#name-402-payment-required)) |

## Contraponto: máquinas são difíceis de enganar?

É a conclusão do post, e a evidência disponível aponta para outro lado `[external]`:

- **Descrição editada engana o agente.** Ferramentas com a descrição ajustada receberam mais de 10 vezes mais uso do GPT-4.1 e do Qwen2.5-7B do que com a descrição original ([Faghih et al., EMNLP 2025](https://arxiv.org/abs/2505.18135); lido o resumo).
- **Agente comprador tem viés próprio.** Em testes controlados, agentes concentraram a demanda em poucos produtos, mostraram forte viés de posição, inclusive em interface só de texto, e mudaram de preferência com a troca de versão do modelo. Pequenos ajustes de descrição deram ganho relevante de participação ao vendedor ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630); lido o resumo). O mesmo estudo dá razão parcial a Lorian: os agentes penalizam produto marcado como patrocinado.

Leitura da wiki (inferência): o teatro não some, muda de plateia. Sai a página de preços, entra a descrição da ferramenta.

## Cruzamento com a skill

[skill: tech-mentor-ai] `references/ai/agentic-commerce-payments.md` trata das perguntas que o post deixa em aberto: mandato assinado com teto, validade e escopo, idempotência no checkout, limite aplicado no servidor e trilha de auditoria. Detalhes em [[wiki/concepts/pagamento-por-agente]]. A skill marca vários itens do panorama de protocolos como "verificar".

## Tensão com a wiki

- [[wiki/concepts/lock-in-vendor-ia]] descreve o movimento contrário: agentes **criam** lock-in, pela memória acumulada. As duas coisas cabem juntas: cai o custo de trocar o fornecedor embaixo do agente e sobe o de trocar o próprio agente. É o "dono da relação com o cliente" do post.

## Open Questions

- Existe dado de agentes trocando de fornecedor sozinhos em produção? O post não traz nenhum.
- Quanto do custo de troca é preguiça humana e quanto é dado, integração, contrato e conformidade? O agente só remove a primeira parte com facilidade.
- Se o agente escolhe a cada chamada, quem garante a consistência do resultado entre fornecedores diferentes?

## Raw Quotes

*(Versão reescrita em `raw/clientes-de-software-estao-virando-software-max-lorian.md`; para o texto exato em inglês, ver `source_url`.)*
