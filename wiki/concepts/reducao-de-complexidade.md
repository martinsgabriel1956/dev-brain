---
type: concept
title: "Redução de Complexidade como Trabalho do Engenheiro"
aliases: ["reduzir complexidade", "simplificar", "complexidade é o inimigo"]
date_created: 2026-09-29
date_updated: 2026-12-03
source_count: 5
tags: [complexidade, engenharia-de-software, simplicidade, design]
skill: tech-mentor-testing
status: stub
---

# Redução de Complexidade como Trabalho do Engenheiro

Tese de [[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]]: engenharia de software é complicada, então a melhor descrição do trabalho é **tornar tudo o mais simples possível** — complexidade é "muito, muito ruim". É nessa parte que se deve realmente usar o cérebro.

Duas vias descritas pela fonte:

1. **Práticas de programação:** código elegante, padrões OOP certos no momento certo, programação funcional quando faz sentido, refatoração, evitar dívida técnica/código espaguete (o artigo só lista; não detalha).
2. **Metodologia de trabalho** (foco do artigo): decompor a tarefa em passos pequenos ([[wiki/concepts/atomic-commits]]), especificar antes de codar ([[wiki/concepts/bdd]]), e concentrar o pensamento no momento certo ([[wiki/concepts/pensar-na-hora-certa]]).

## Ligações

- A distinção clássica entre [[wiki/concepts/complexidade-acidental]] e [[wiki/concepts/essential-complexity]] dá o critério do que *pode* ser reduzido: a fonte não a menciona, então isso é **inferência** desta wiki.
- Dividir uma tarefa grande em etapas menores é chamado pela fonte de "a receita clássica para reduzir complexidade".
- Contraste: [[wiki/concepts/complexidade-como-estrategia]] (complexidade usada como proteção de emprego).

## As duas abordagens de Ousterhout

O cap. 1 de *A Philosophy of Software Design* ([[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]) divide o combate à complexidade em duas abordagens. A primeira é **eliminá-la**, deixando o código mais simples e óbvio, por exemplo removendo casos especiais ou usando identificadores de forma consistente. A segunda é **encapsulá-la** com design modular, para que ninguém precise ver toda a complexidade do sistema de uma vez (ver [[wiki/concepts/modulo-profundo]]). Ele também diz que a complexidade sempre cresce. Designs simples não a zeram: eles deixam o sistema crescer mais antes de ela ficar avassaladora. Isso dá mais base à tese desta página, que até aqui tinha uma fonte só.

## Por que encapsular funciona: $C = \sum_p c_p t_p$

O cap. 2 dá a base para a segunda abordagem: a complexidade total é a de cada parte pesada pelo tempo que os desenvolvedores passam nela. Uma parte complicada que quase nunca é tocada pesa pouco, e "isolar a complexidade em um lugar onde ela nunca será vista é quase tão bom quanto eliminá-la" ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]). O mesmo capítulo explica por que a complexidade sempre cresce: ela é [[wiki/concepts/complexidade-incremental|incremental]] e só se segura com "tolerância zero".

## Eliminar casos especiais na prática (cap. 6)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] dá o exemplo da primeira abordagem do cap. 1 (eliminar): a seleção do editor sempre existe, e "nenhuma seleção" vira seleção vazia, sem nenhuma verificação especial (6.8). Ver [[wiki/concepts/eliminar-casos-especiais]].

## Complexidade como tema único do livro (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] começa: "Este livro trata de apenas uma coisa: complexidade." Para [[wiki/entities/john-ousterhout]], lidar com ela é "o desafio mais importante no design de software". A conclusão reforça a tese desta página e lhe dá um argumento a mais: além de produtividade, reduzir complexidade torna a programação mais agradável, porque sobra mais tempo para projetar e menos para caçar bugs.

## Key Sources

- [[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]]
- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] — as duas abordagens gerais de Ousterhout: eliminar e encapsular
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — fórmula da complexidade ponderada pelo tempo; isolar ≈ eliminar
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — 6.8: seleção vazia como exemplo de eliminar casos especiais
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: complexidade como o desafio mais importante do design; simplicidade torna o trabalho mais agradável
