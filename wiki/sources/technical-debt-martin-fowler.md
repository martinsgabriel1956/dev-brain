---
type: source
title: "Technical Debt (Martin Fowler)"
aliases: ["TechnicalDebt", "technical debt (bliki)", "dívida técnica (Fowler)", "cruft (bliki)"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_file: /home/nemomartins/Documentos/new/dev-study/raw/technical-debt-martin-fowler.md
source_url: "https://martinfowler.com/bliki/TechnicalDebt.html"
author: "Martin Fowler"
date_published: 2019-05-21
date_ingested: 2026-12-11
source_count: 0
tags: [tech-debt, cruft, qualidade-interna, refatoracao, produtividade, martin-fowler, bliki]
skill: tech-mentor-leadership
status: stable
---

# Technical Debt (Martin Fowler)

## TL;DR

Bliki entry de [[wiki/entities/martin-fowler]] (2003, reescrita em 2019) que define a metáfora de [[wiki/entities/ward-cunningham]]: [[wiki/concepts/cruft]] é deficiência de qualidade interna que torna o sistema mais difícil de mudar; o esforço extra por funcionalidade são os **juros**, e limpar o cruft é pagar o **principal**. Como produtividade não se mede, a conta não fecha em planilha, então o conselho é amortizar aos poucos, o que concentra a limpeza onde o código muda mais. Juros só são cobrados quando se mexe no código, então área ruim e estável pode ficar; área muito ativa pede tolerância zero. Usar a metáfora para justificar descuido é o erro comum: a dívida só acelera abaixo da [[wiki/concepts/design-stamina-hypothesis|design payoff line]], atingida em semanas. Ver [[wiki/concepts/tech-debt]].

## Key Claims

- **Cruft é o objeto; dívida é a metáfora.** Cruft = deficiências de qualidade interna que deixam modificar e estender mais difícil do que precisaria. A metáfora é de Ward Cunningham (OOPSLA 1992, segundo Fowler). → [[wiki/concepts/cruft]]
  *Evidence:* primeiro parágrafo e seção de leituras.
- **Juros e principal, com números.** Feature de 4 dias leva 6 com cruft (2 dias de juros). Limpar custa 5 (principal). Para uma feature só, 9 > 6, não compensa; com mais duas features parecidas, compensa.
  *Evidence:* exemplo dos módulos confusos.
- **A conta não é objetiva.** Não se mede produtividade (*CannotMeasureProductivity*), e as três estimativas envolvidas (feature com cruft, sem cruft, custo da limpeza) são imprecisas. → tensão com [[wiki/concepts/debt-ratio-sqale]]
- **Amortizar aos poucos é o caminho geralmente melhor.** Dois dias a mais na primeira feature podem baixar os juros seguintes para um dia. Efeito colateral desejado: a limpeza se concentra onde o código muda mais. → [[wiki/concepts/boy-scout-rule]], [[wiki/concepts/refatoracao]]
- **Juros são cobrados por uso, não por tempo.** É onde a metáfora falha, diz Fowler. Cruft em área estável pode ficar; em área de muita atividade, tolerância zero. E o cruft cresce justamente onde há mais mudanças sem cuidado com qualidade. → [[wiki/concepts/hotspot-analysis]], [[wiki/concepts/entropia-de-software]]
- **A metáfora vira desculpa.** "Feature urgente, então contraímos dívida" quase nunca é bem analisado: o cruft cobra rápido e desacelera as próprias features urgentes; times "estouram todos os cartões" e ainda entregam mais tarde. Dívida só acelera abaixo da design payoff line, que os times atingem em semanas, não meses. → [[wiki/concepts/design-stamina-hypothesis]], [[wiki/concepts/tech-debt-como-ferramenta]]
- **Classificar dívida:** deliberada ou não, prudente ou imprudente, no *TechnicalDebtQuadrant*. → [[wiki/concepts/quadrante-de-fowler]]
- **Qualidade interna barateia, não encarece** (quadro do artigo *Is High Quality Software Worth the Cost?*, 2019): o debate qualidade × features supõe que qualidade custa mais; Fowler diz que a qualidade interna remove o cruft que desacelera. Só o chamado está no post; o artigo não foi ingerido.
- **Leituras citadas, em uma linha cada:** McConnell (manter baixa a dívida não intencional abre espaço para a intencional; "pagamentos mínimos" altos em embarcados); Kniberg (dívida antiga é a pior; teto de dívida qualitativo); Dietrich (custo humano: brigas, habilidades atrofiadas, saída de gente); Scott Wood (*technical inflation*: ficar para trás da plataforma até perder compatibilidade); Panariti (*deficit programming*).

## Entities

[[wiki/entities/martin-fowler]] · [[wiki/entities/ward-cunningham]]

## Concepts

[[wiki/concepts/tech-debt]] · [[wiki/concepts/cruft]] · [[wiki/concepts/quadrante-de-fowler]] · [[wiki/concepts/tech-debt-como-ferramenta]] · [[wiki/concepts/design-stamina-hypothesis]] · [[wiki/concepts/hotspot-analysis]] · [[wiki/concepts/boy-scout-rule]] · [[wiki/concepts/refatoracao]] · [[wiki/concepts/entropia-de-software]] · [[wiki/concepts/debt-ratio-sqale]]

## Cruzamento com a skill

[skill: tech-mentor-leadership] `references/tech-debt-management.md` diz que "código sem testes que raramente muda" **não é** débito, e prioriza por hotspot (complexidade × frequência de commits). Fowler chega ao mesmo critério por outra via: o cruft continua sendo dívida, só não cobra juros enquanto ninguém mexe. A diferença é de vocabulário, não de decisão. Já a seção "Comunicando Débito ao Negócio" pede números ("40% mais tempo por feature", "~R$X/mês"); Fowler avisa que essas estimativas são de baixa precisão. Usáveis como argumento, não como medição.

## Tensão com a wiki

- [[wiki/concepts/debt-ratio-sqale]] trata a dívida como quantificável em dias e percentual. Fowler diz que nenhum dos custos é objetivamente mensurável. Não é contradição direta (SQALE mede custo estimado de remediação, não juros nem ganho de produtividade), mas o número do SonarQube não responde à pergunta que Fowler faz: limpar compensa?
- A wiki tinha "pague depois, **se** sobreviver" ([[wiki/concepts/quadrante-de-fowler]]). Fowler não discorda, mas acrescenta que quem contrai dívida por urgência quase sempre faz mal a análise. Mesmo sentido da tensão registrada na ingestão de [[wiki/sources/design-stamina-hypothesis-martin-fowler]].

## Open Questions

- *TechnicalDebtQuadrant* e *CannotMeasureProductivity* (bliki) e o artigo *Is High Quality Software Worth the Cost?* continuam sem ingestão. O quadrante está na wiki só por fontes secundárias.
- "Semanas, não meses" aparece de novo sem dado, agora 12 anos depois do artigo de 2007.
- O teto de dívida de Kniberg e os pagamentos mínimos de McConnell não têm página; candidatos se aparecerem em outra fonte.

## Raw Quotes

> "teams hit that line in weeks rather than months"
