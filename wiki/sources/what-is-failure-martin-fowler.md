---
type: source
title: "What Is Failure (Martin Fowler)"
aliases: ["WhatIsFailure", "what is failure (bliki)", "o que é fracasso (Fowler)"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/what-is-failure-martin-fowler.md
source_url: "https://martinfowler.com/bliki/WhatIsFailure.html"
author: "Martin Fowler"
date_published: 2003-05-15
date_ingested: 2026-12-17
source_count: 0
tags: [estimativas, gestao-de-projetos, metricas, roi, chaos-report, martin-fowler, bliki]
skill: tech-mentor-leadership
status: stable
---

# What Is Failure (Martin Fowler)

## TL;DR

Bliki entry curta (2003) de [[wiki/entities/martin-fowler]] contra a manchete do CHAOS report, do [[wiki/entities/standish-group]], de que só 34% dos projetos de software têm sucesso. Atrasar ou estourar o orçamento mostra que a **estimativa** falhou, não o projeto. Sucesso seria retorno sobre o investimento, que quase nunca se consegue medir; na prática, sobra a satisfação do negócio em relação ao custo. Ver [[wiki/concepts/sucesso-de-projeto-de-software]].

## Key Claims

- **O critério do CHAOS report é prazo, orçamento e a maior parte das funcionalidades previstas.** Por ele, 34% dos projetos têm sucesso, contra 28% em 2001. → [[wiki/concepts/triade-escopo-tempo-custo-qualidade]]
  *Evidence:* citação do relatório, com link para o release do Standish Group.
- **Cumprir o plano não é o mesmo que ter sucesso.** O Windows 95 atrasou muito e foi um enorme sucesso comercial para a [[wiki/entities/microsoft]]. → [[wiki/concepts/windows]]
  *Evidence:* um único exemplo, sem números.
- **Quem falha no atraso é a estimativa.** O relatório registraria fracasso de estimativa, não de projeto. → [[wiki/concepts/estimativas-de-software]]
  *Evidence:* argumento conceitual, sem dado.
- **A medida certa seria o ROI, e ela quase nunca está disponível.** Fowler remete a *CannotMeasureProductivity*. → [[wiki/concepts/design-stamina-hypothesis]], [[wiki/concepts/output-vs-outcome]]
- **Sobra um critério vago, e tudo bem:** satisfação do negócio relativa ao custo. Boa parte das atividades de negócio é igualmente imprecisa. → [[wiki/concepts/dev-e-negocio]]

## Entities

[[wiki/entities/martin-fowler]] · [[wiki/entities/standish-group]] · [[wiki/entities/microsoft]]

## Concepts

[[wiki/concepts/sucesso-de-projeto-de-software]] · [[wiki/concepts/estimativas-de-software]] · [[wiki/concepts/triade-escopo-tempo-custo-qualidade]] · [[wiki/concepts/output-vs-outcome]] · [[wiki/concepts/dev-e-negocio]] · [[wiki/concepts/goodharts-law]] · [[wiki/concepts/design-stamina-hypothesis]] · [[wiki/concepts/roi-de-ia]] · [[wiki/concepts/windows]]

## Conferência com o CHAOS report `[external]`

Conferido no *Extreme CHAOS* (Standish Group, 2001, [PDF](https://www.cin.ufpe.br/~gmp/docs/papers/extreme_chaos2001.pdf)), a edição de onde vêm os 28% que Fowler cita:

- **O relatório não chama atraso de fracasso.** São três categorias: *successful* (28%), *challenged* (49%: entregue e em uso, mas com atraso, custo maior e menos funcionalidades) e *failed* (23%: cancelado ou nunca implantado). Ler "34% de sucesso" como "66% de fracasso" soma projetos entregues com projetos cancelados. A crítica de Fowler acerta o rótulo "sucesso" e a categoria *challenged*, mas não a *failed*.
- **O critério de 2001 era mais duro do que o post diz:** *todas* as funcionalidades especificadas no início, não a maior parte. Não localizei o texto de 2003 para saber se o critério mudou.
- **Os 28%** são do estudo de 2000, publicado em 2001.

**Depois do post:**

- Eveleens e Verhoef (*The Rise and Fall of the Chaos Report Figures*, [IEEE Software, 2010](https://ieeexplore.ieee.org/document/5232804)) chegam a conclusão próxima: as definições medem só acerto de estimativa, e de um lado só, e guiar-se por elas estraga a prática de estimar. Lido apenas por resumo de busca, não o artigo.
- Em 2015 o próprio Standish trocou o critério para prazo e orçamento "com resultado satisfatório". Segundo Jennifer Lynch, eles viram muitos projetos que cumpriam prazo, custo e escopo sem devolver valor à organização ([InfoQ](https://www.infoq.com/articles/standish-chaos-2015)). É parte do argumento de Fowler, doze anos depois; prazo e orçamento continuam no critério.

## Cruzamento com a skill

[skill: tech-mentor-leadership] `references/engineering-management.md` lista causas previsíveis de erro de estimativa (dependência externa, trabalho invisível, viés de otimismo) e recomenda comunicar intervalos em vez de um número. É o lado prático do argumento: se o que falha é a estimativa, o conserto está em como se estima e se comunica.

## Tensão com a wiki

- [[wiki/sources/microservicos-vs-monolito-modular]] cita "big-bang rewrites falham em ~80% dos casos (Standish Group)". Sem saber se "falham" inclui os *challenged*, o número não diz quantos foram cancelados.

## Open Questions

- Quando o atraso *é* fracasso do projeto? O post não trata de valor que depende da data (obrigação legal, evento, janela de mercado).
- *CannotMeasureProductivity* foi lido para conferência, mas não ingerido. Nele Fowler aprofunda o critério: um projeto de sucesso entrega mais valor de negócio do que custou.
- Os comentários de Esther Derby (2003), linkados no fim do post, não foram lidos.

## Raw Quotes

*(Versão reescrita em `raw/what-is-failure-martin-fowler.md`; para o texto exato em inglês, ver `source_url`.)*
