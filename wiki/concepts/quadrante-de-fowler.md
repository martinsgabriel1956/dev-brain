---
type: concept
title: "Quadrante de Fowler (Tech Debt)"
aliases: ["quadrante fowler", "fowler tech debt quadrant", "tech debt quadrant"]
date_created: 2026-06-02
date_updated: 2026-12-11
source_count: 5
tags: [tech-debt, fowler, planejamento, engenharia, decisao]
skill: tech-mentor-leadership
status: stable
---

# Quadrante de Fowler (Tech Debt)

## TL;DR

Framework de [[wiki/entities/martin-fowler]] para categorizar tech debt em dois eixos: Deliberado vs. Inadvertido e Prudente vs. Imprudente. Apenas o debt Prudente+Deliberado é aceitável como ferramenta consciente de engenharia.

## Os Quatro Quadrantes

|  | **Deliberado** | **Inadvertido** |
|--|---------------|-----------------|
| **Prudente** | "Precisamos lançar agora, refatoramos depois" | "Agora sabemos como deveríamos ter feito" |
| **Imprudente** | "Não temos tempo para design" | "O que é design?" |

## O Único Debt Aceitável

Apenas o **Prudente + Deliberado** é uma ferramenta válida:
- Você conhece o custo
- Você escolhe conscientemente aceitar
- Você tem plano (condicional) de pagar

Os outros três quadrantes são falhas de processo ou competência.

## Relação com Velocidade de Validação

Na fase de validação de um produto/feature:
- A maioria das features falha
- Construir com arquitetura perfeita para algo que será descartado é desperdício
- Tech debt Prudente+Deliberado permite validar a ideia rapidamente

> "Faça o deploy com debt. Pague depois. **Se** sobreviver. Palavra-chave: se." — [[wiki/sources/5-principles-that-changed-me-as-a-programmer]]

## Quando Pagar o Debt

Se a feature sobreviver à validação e entrar em manutenção ativa, o debt deve ser pago antes que:
- O time cresça e o custo cognitivo se multiplique
- A complexidade impeça novas features
- O debt inadvertido se acumule em cima do deliberado

## Depois de Categorizar: Medir e Priorizar

O quadrante decide *se* tomar dívida conscientemente, mas não diz quanto tempo alocar para pagá-la nem por onde começar. [[wiki/sources/tech-debt-guia-completo-gestao-metricas]] cobre essa camada seguinte, hoje ausente desta página: modelos concretos de alocação de tempo (regra dos 20%, regra dos 25% do Shopify), mensuração formal via [[wiki/concepts/debt-ratio-sqale]] e priorização via [[wiki/concepts/hotspot-analysis]] e [[wiki/concepts/paid-framework]] — ver detalhamento em [[wiki/concepts/tech-debt-como-ferramenta]].

## Reformulação Sem Vocabulário de Quadrante

[[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] chega ao mesmo raciocínio central por outra porta, sem citar Fowler nominalmente: pressão de prazo pode levar a um atalho racional, mas "a solução ideal deveria virar dívida técnica e ser tratada posteriormente com o devido rigor" — exatamente a definição de debt Prudente+Deliberado. A fonte adiciona uma ressalva importante do lado oposto: não normalizar qualquer atalho como "culpa do contexto" é tão importante quanto reconhecer o contexto real — ver [[wiki/concepts/fatores-nao-tecnicos-qualidade-de-codigo]].

## Condição Extra: Abaixo da Design Payoff Line

[[wiki/sources/design-stamina-hypothesis-martin-fowler]] (2007) acrescenta uma condição ao Prudente + Deliberado: mesmo consciente e com plano de pagamento, a dívida só compensa se a entrega estiver abaixo da [[wiki/concepts/design-stamina-hypothesis|design payoff line]]. Acima dela, cortar design sempre atrasa a entrega. Fowler põe essa linha em semanas, não meses. A frase-modelo do quadrante Imprudente + Deliberado ("não temos tempo para design") é o discurso que o artigo rebate.

## De onde vem o quadrante

Em [[wiki/sources/technical-debt-martin-fowler]] (2019), Fowler conta que chegou ao quadrante por causa dos debates sobre se certos tipos de [[wiki/concepts/cruft]] deviam ou não ser chamados de dívida: em vez de decidir o que conta, perguntar se foi deliberada e se foi prudente. O mesmo post diz que a justificativa típica do Prudente + Deliberado ("feature urgente, contraímos dívida") quase nunca é bem analisada, porque o cruft cobra rápido e desacelera as próprias features urgentes.

## Key Sources

- [[wiki/sources/5-principles-that-changed-me-as-a-programmer]]
- [[wiki/sources/tech-debt-guia-completo-gestao-metricas]] — modelos de alocação de tempo e mensuração formal, camada complementar ao quadrante
- [[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] — mesma lógica Prudente+Deliberado reformulada sem citar Fowler, com ressalva contra normalizar atalho como desculpa
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — condição extra para o Prudente + Deliberado: entrega abaixo da payoff line (semanas, não meses)
- [[wiki/sources/technical-debt-martin-fowler]] — origem do quadrante (classificar em vez de discutir o que conta como dívida) e alerta de que a dívida por urgência quase sempre é mal analisada
