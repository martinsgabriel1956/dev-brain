---
type: concept
title: "Design Stamina Hypothesis"
aliases: ["hipótese da estamina do design", "design stamina", "design payoff line", "linha de retorno do design"]
date_created: 2026-12-09
date_updated: 2026-12-17
source_count: 4
tags: [martin-fowler, arquitetura, design, tech-debt, refatoracao, monolito, yagni, produtividade]
skill: tech-mentor-leadership
status: stable
---

# Design Stamina Hypothesis

Hipótese de [[wiki/entities/martin-fowler]] (bliki, 2007, fonte primária em [[wiki/sources/design-stamina-hypothesis-martin-fowler]]): esforço de design se paga porque mantém o software fácil de evoluir. Sem design, o projeto entrega mais no começo, mas a base de código se deteriora e a produtividade cai; com bom design, a produtividade fica mais constante. As curvas de funcionalidade acumulada se cruzam na **design payoff line**.

## O gráfico

Eixo horizontal: tempo. Eixo vertical: funcionalidade entregue, acumulada. A produtividade é a inclinação da curva.

- **Sem design:** sobe mais rápido no início (não gasta esforço com design) e depois achata, porque o código fica difícil de mudar ([[wiki/concepts/entropia-de-software]]).
- **Com bom design:** começa abaixo e mantém a inclinação.
- **Payoff line:** ponto em que o projeto com design ultrapassa o outro e segue à frente.

"Design" aqui vale tanto para [[wiki/concepts/bduf|design up-front]] quanto para [[wiki/concepts/emergent-design|design evolutivo]]. A hipótese não escolhe entre os dois; compara esforço de design com nenhum.

## Corolário e o limite da dívida técnica

- Entrega **abaixo** da linha: trocar qualidade de design por velocidade pode compensar.
- Entrega **acima** da linha: a troca é ilusória; cortar design sempre atrasa.
- Para [[wiki/concepts/tech-debt]], isso é um segundo teste: não basta o valor entregue superar os juros, a entrega tem de estar abaixo da linha. Ver [[wiki/concepts/quadrante-de-fowler]] e [[wiki/concepts/tech-debt-como-ferramenta]].

Onde fica a linha é a discordância real. Fowler a põe em **semanas, não meses**, mais baixa do que a maioria imagina.

## Por que "hipótese"

Não dá para medir produtividade nem qualidade de design, então não há como testá-la. Fowler a assume como axioma por julgamento (toda a obra dele sobre design depende dela) sem esconder essa fraqueza.

## Como a Shopify usa

Em [[wiki/sources/desconstruindo-o-monolito-shopify]], é o argumento para não arquitetar cedo demais: no início dá para trocar qualidade de design por tempo de mercado, e o sinal de investir é a velocidade de entrega cair. Foi o que a [[wiki/entities/shopify]] viu em 2016, e a resposta foi o [[wiki/concepts/monolito-modular]], não microsserviços.

**Tensão com a fonte primária:** Fowler é mais restritivo. A linha fica em semanas, e (inferência a partir do gráfico) a velocidade cai antes do cruzamento das curvas, então esperar a queda aparecer já é estar perto ou além da linha. A leitura "refatorar o mais tarde possível" é da Shopify, não de Fowler. Detalhe em [[wiki/sources/design-stamina-hypothesis-martin-fowler]].

## Relacionados

[[wiki/concepts/monolith-first]] · [[wiki/concepts/arquitetura-de-sacrificio]] · [[wiki/concepts/yagni]] · [[wiki/concepts/tech-debt]] · [[wiki/concepts/refatoracao]] · [[wiki/concepts/triade-escopo-tempo-custo-qualidade]]

## Reafirmada em 2019

Em [[wiki/sources/technical-debt-martin-fowler]], reescrito em 2019, Fowler repete a conclusão doze anos depois: contrair dívida para acelerar só funciona abaixo da payoff line, e os times chegam a ela "em semanas, não meses". Continua sem dado; é o mesmo julgamento.

## A Mesma Dificuldade de Medir, em 2003

A razão que impede testar a hipótese aparece em [[wiki/sources/what-is-failure-martin-fowler]]: ao definir sucesso de projeto, Fowler aponta o ROI como medida ideal e o descarta na prática remetendo a *CannotMeasureProductivity*. Nos dois textos ele prefere assumir um julgamento a adotar um número ruim.

## Key sources

- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — **fonte primária** (Fowler, 2007): gráfico, payoff line, corolário, "semanas, não meses"
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — citada na conclusão como base para "refatorar o mais tarde possível"
- [[wiki/sources/technical-debt-martin-fowler]] — 2019: reafirma a payoff line em semanas, agora no post que define a metáfora
- [[wiki/sources/what-is-failure-martin-fowler]] — 2003: mesmo limite de medição, aplicado ao sucesso de projetos
