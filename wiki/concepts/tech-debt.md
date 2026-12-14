---
type: concept
title: "Tech Debt"
aliases: ["dívida técnica", "débito técnico", "technical debt"]
date_created: 2026-09-22
date_updated: 2026-12-14
source_count: 9
tags: [tech-debt, cruft, qualidade-interna]
skill: tech-mentor-leadership
status: draft
---

# Tech Debt

## TL;DR

Metáfora de [[wiki/entities/ward-cunningham]] (OOPSLA 1992) para lidar com [[wiki/concepts/cruft]], as deficiências de qualidade interna que tornam o sistema mais difícil de mudar. Fonte primária na wiki: [[wiki/sources/technical-debt-martin-fowler]] (Fowler, 2003/2019).

- **Juros:** esforço extra que cada mudança paga por causa do cruft. **Principal:** esforço para removê-lo.
- **Juros por uso, não por tempo:** só se paga ao mexer no código. Área ruim e estável pode ficar; área muito ativa pede tolerância zero. É onde a metáfora diverge da dívida financeira.
- **Amortizar aos poucos:** como não se mede produtividade, a conta é estimativa; limpar um pouco a cada mudança concentra o esforço onde o código mais muda.
- **Não é licença para descuido:** contrair dívida por urgência só acelera abaixo da [[wiki/concepts/design-stamina-hypothesis|design payoff line]] (semanas). Tipos de dívida: [[wiki/concepts/quadrante-de-fowler]]. Uso consciente: [[wiki/concepts/tech-debt-como-ferramenta]].

## Contexto das citações

- Em [[wiki/concepts/ciclo-da-desgraca-software]]: [[wiki/concepts/tech-debt]] — dívida técnica como causa raiz do ciclo
- Em [[wiki/concepts/complexidade-como-estrategia]]: [[wiki/concepts/tech-debt]] — complexidade artificial acumula como dívida técnica

## Pendências

A página nasceu de lint como stub; com [[wiki/sources/technical-debt-martin-fowler]] passou a `draft`. Falta a fonte primária do quadrante (*TechnicalDebtQuadrant*) e o texto de Cunningham de 1992.

## Caso: ACL que sobrevive à migração

[[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]]: camada anticorrupção que vira débito técnico após a migração; caso do job + tabela de DW. Ver [[wiki/concepts/acl-permanencia-como-debito-tecnico]].

## Até onde a analogia vale: a design payoff line

Em [[wiki/sources/design-stamina-hypothesis-martin-fowler]], Fowler chama a dívida técnica de "analogia fantástica", mas impõe um limite: negligenciar design economiza tempo agora e acumula dívida que desacelera depois, e contrair dívida só vale abaixo da [[wiki/concepts/design-stamina-hypothesis|design payoff line]]. Acima dela é como pegar um empréstimo e demorar tanto a usar o principal que os juros já passaram do ganho. Dois testes, então: o valor entregue supera os juros? A entrega está abaixo da linha?

## Ceticismo do Pragmatic Programmer

O Tópico 3 chama "dívida técnica" de nome otimista para o apodrecimento de software, com a noção implícita de que será paga, e completa: "Provavelmente não vão" [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]. É o contraponto à [[wiki/concepts/tech-debt-como-ferramenta|dívida deliberada e prudente]]: o livro descreve o caso comum, sem plano de pagamento, que o quadrante de Fowler chama de imprudente. A saída do livro para quando não dá para pagar já é "fechar com tapumes" ([[wiki/concepts/janelas-quebradas]]): conter e deixar visível.

## Key sources

- [[wiki/concepts/ciclo-da-desgraca-software]]
- [[wiki/concepts/complexidade-como-estrategia]]
- [[wiki/sources/3-erros-que-minam-confianca-como-dev-andre-casciotti]] — entregar com dívida é aceitável se for decisão consciente e alinhada com o time; correr por medo do prazo acumula dívida e bugs
- [[wiki/sources/como-ser-dev-essencial-e-ganhar-mais-andre-casciotti]] — expor dívida ao chefe com impacto concreto (1h vira 5h) e sinalizar ao time o que ficou faltando ao entregar
- [[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] — Caso: ACL que sobrevive à migração

- [[wiki/sources/como-acabar-com-inseguranca-ao-entregar-codigo-andre-casciotti]] — Gambiarra por pressa só é aceitável se consciente e reportada ([[wiki/concepts/escolhas-conscientes-sob-pressao]])
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]] — a gambiarra "para limpar depois" como falácia da lebre; posição mais dura que a de dívida consciente
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software]] — priorizar só comportamento gasta o valor maior, a estrutura; ver [[wiki/concepts/dois-valores-do-software]]
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — fonte primária de Fowler sobre o limite da metáfora: dívida só compensa abaixo da design payoff line
- [[wiki/sources/technical-debt-martin-fowler]] — **fonte primária** da metáfora: cruft, juros e principal, juros por uso, amortização gradual, metáfora como desculpa
- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]] — "provavelmente não vão" pagar; janelas quebradas e tapumes
