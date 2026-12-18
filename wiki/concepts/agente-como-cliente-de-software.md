---
type: concept
title: "Agente como Cliente de Software"
aliases: ["agent as customer", "cliente-máquina", "machine customer", "produto para agentes"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [agentes-ia, saas, api, produto, mercado-de-ia]
skill: tech-mentor-ai
status: draft
---

# Agente como Cliente de Software

Situação em que um agente de IA descobre, compara, contrata e opera um serviço em nome de alguém. A pessoa continua pagando e definindo o objetivo, mas pode nunca abrir o site do produto escolhido [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]].

## O que muda para quem vende

| Comprador humano | Agente |
|---|---|
| Landing page, marca, depoimento | Descrição da capacidade, em texto que a máquina lê |
| Plano "Pro" | Custo por operação, latência, taxa de erro |
| Escolhe uma vez e cria hábito | Pode reavaliar a cada uso ([[wiki/concepts/custo-de-troca]]) |
| Aprende a interface | Chama a API ou uma tool via [[wiki/concepts/model-context-protocol\|MCP]] |
| Cadastro e cartão | Identidade, escopo e [[wiki/concepts/pagamento-por-agente]] |

A unidade de competição tende a passar do produto para a tarefa, e o valor, para quem controla o agente que escolhe o fornecedor [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]. É a mesma lógica de [[wiki/concepts/camada-de-aplicacao-vs-modelo]].

## O agente não é um comprador racional

A tese supõe que o agente compara com frieza. Os testes mostram outra coisa `[external]`:

- Editar só a descrição de uma ferramenta multiplicou seu uso por mais de 10 em dois modelos ([Faghih et al., 2025](https://arxiv.org/abs/2505.18135)).
- Agentes compradores têm viés de posição, concentram a demanda em poucos produtos e mudam de preferência quando o modelo é atualizado ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630)).

Ou seja, otimizar a descrição para agentes pode virar o novo [[wiki/concepts/seo]], com o mesmo incentivo a abuso (inferência da wiki). Descrição de ferramenta de terceiro também é vetor de [[wiki/concepts/prompt-injection]].

## Como preparar um produto

Síntese do post e da skill:

1. Contrato de API estável e documentado, com limites e erros explícitos ([[wiki/concepts/contrato-de-api]]).
2. Preço legível por máquina e custo unitário calculável.
3. Credencial com escopo estreito ([[wiki/concepts/principio-do-menor-privilegio]]).
4. Operações com efeito aceitam repetição: o agente pode refazer a chamada ([[wiki/concepts/idempotencia]]) [skill: tech-mentor-ai].
5. Distinguir agente legítimo de robô abusivo, em vez de bloquear todo tráfego automatizado ([[wiki/concepts/bot-detection]]).

## Quando a tese não vale

Compra que passa por contrato, conformidade ou migração de dados ([[wiki/concepts/venda-corporativa-b2b]]) continua lenta e humana. O cenário é mais plausível em serviço sem estado e intercambiável, como OCR ou geração de PDF, que são os exemplos do próprio post (inferência da wiki). Não há dado de adoção na fonte.

## Key Sources

- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] — a tese, seus exemplos e as ressalvas
