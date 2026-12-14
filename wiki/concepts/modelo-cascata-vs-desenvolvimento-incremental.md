---
type: concept
title: "Modelo Cascata vs. Desenvolvimento Incremental"
aliases: ["waterfall", "waterfall model", "agile design", "design incremental"]
date_created: 2026-07-10
date_updated: 2026-12-14
source_count: 8
tags: [waterfall, agile, design, processo, ousterhout, complexidade]
skill: tech-mentor-backend
status: draft
---

# Modelo Cascata vs. Desenvolvimento Incremental

## TL;DR

Modelo cascata (waterfall): projeto dividido em fases discretas e sequenciais (requisitos → design → codificação → testes → manutenção), com o design congelado ao final da fase de design. Desenvolvimento incremental (ágil): o design foca em um pequeno subconjunto da funcionalidade por vez, é implementado, avaliado, e o próximo subconjunto se beneficia dos problemas descobertos no anterior.

## Por que o cascata falha estruturalmente para software

Segundo [[wiki/entities/john-ousterhout]], o cascata funciona em engenharia física (prédios, navios, pontes) porque é possível visualizar o design inteiro antecipadamente. Software é intrinsecamente mais complexo — não dá para visualizar todas as implicações de um design grande antes de construir algo. O resultado: os problemas do design inicial só aparecem quando a implementação já está avançada, mas o modelo cascata não tem mecanismo para revisar o design nesse ponto (os designers já passaram para outros projetos). Desenvolvedores então remendam os problemas sem mudar o design geral — o que causa explosão de complexidade.

## Por que o incremental funciona especificamente para software

Software é maleável o suficiente para permitir mudanças de design significativas no meio da implementação — uma propriedade que sistemas físicos não têm (não é prático mudar o número de torres de uma ponte no meio da construção). Cada iteração expõe problemas do design existente antes do próximo conjunto de features ser projetado; problemas do design inicial são corrigidos enquanto o sistema ainda é pequeno.

Consequência: **design de software nunca termina**. É um processo contínuo ao longo de toda a vida do sistema, o que implica redesign contínuo — o design inicial de um componente quase nunca é o melhor possível, e desenvolvedores devem planejar gastar uma fração do tempo em melhorias de design, não tratar design como fase concluída.

## Relação com outros conceitos

- [[wiki/concepts/modulo-profundo]] — a estratégia de encapsulamento (design modular) que este texto introduz como uma das duas formas gerais de combater complexidade; módulos profundos são o desenvolvimento detalhado dessa estratégia.
- [[wiki/concepts/accidental-complexity]] — a "explosão de complexidade" do cascata remendado é um exemplo direto de complexidade acidental se acumulando por falta de revisão de design.
- [[wiki/concepts/arquitetura-de-software]] — decisão arquitetural via cascata (congelada cedo) vs. via incremental (revisada continuamente) é uma tensão central de como estruturar processos de arquitetura.

## Agile como incremental "por feature", não por abstração — risco de virar tático

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] (Cap. 19) qualifica a defesa do incremental feita no capítulo 1: concorda que agile (incremental e iterativo) é compatível com o argumento contra o cascata, mas aponta um risco — agile foca desenvolvedores em features, não em abstrações, e encoraja adiar decisões de design para entregar software funcionando o quanto antes. Isso pode deslizar para [[wiki/concepts/tech-debt-como-ferramenta|programação tática]] se levado ao extremo. A régua do autor: os incrementos de desenvolvimento deveriam ser **abstrações**, não features — é aceitável adiar todo pensamento sobre uma abstração até que uma feature precise dela, mas quando a abstração é necessária, vale investir tempo para desenhá-la de forma limpa de uma vez (ver [[wiki/concepts/projetar-duas-vezes]]), não construí-la aos pedaços ao longo de várias features. TDD é citado como o exemplo mais extremo desse risco: "test-driven development is tactical programming pure and simple" — foca em fazer o próximo teste passar, não em achar o melhor design.

## Incremental Sem Pacote

[[wiki/sources/agile-is-dead-long-live-agility-dave-thomas]] reduz o incremental a [[wiki/concepts/ciclo-basico-da-agilidade]] e diz que tudo o que for maior que isso é venda. Isso é o oposto do agile por feature criticado acima: Thomas fala de um ciclo fractal, que vale também para decisões de design pequenas.

## Nuances de tradução do argumento central

As duas traduções do cap. 1 divergem em dois pontos deste argumento ([[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]). (1) A versão revisada diz corretamente que não é possível visualizar o design de um sistema grande "bem o suficiente para entender todas as suas implicações". A versão de julho deixa o "o suficiente" qualificar o tamanho do sistema. (2) Sobre as fases depois do design congelado, a revisada diz "estruturar e implementar" e a de julho diz "detalhar e implementar". "Detalhar" fica mais perto do original (*flesh out*, `[external, não verificado]`): no cascata, depois dessa fase, não sobra decisão de design, e é isso que gera os remendos e a "explosão de complexidade".

## Cap. 3: o investimento também é incremental

Na 3.3, o argumento contra o cascata volta como regra de investimento: um investimento inicial gigante, como tentar projetar o sistema inteiro, "é o método cascata, e sabemos que ele não funciona". O bom design surge aos poucos, então o certo é fazer muitos pequenos investimentos contínuos, na faixa de 10 a 20% do tempo ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], [[wiki/concepts/programacao-tatica-vs-estrategica]]).

## O design maduro vem das mudanças (cap. 16)

A introdução do cap. 16 ([[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]]) tira a consequência do incremental: não é possível conceber o design correto desde o início, e o design de um sistema maduro é determinado mais pelas mudanças feitas durante a evolução do que pela concepção inicial. Por isso o cuidado com o design não acaba no projeto inicial; vale para cada modificação.

## Cap. 19 em primeira mão (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] confirma o resumo da seção acima e dá a forma positiva da régua: o ágil (formalizado em 2001) concorda com o incremental, mas o incremento deve ser uma abstração, não uma funcionalidade ([[wiki/concepts/incrementos-como-abstracoes]]). O exemplo do risco tático é o conselho "mínimo de uso específico, refatore depois", que é o [[wiki/concepts/yagni]].

## SDD não é cascata

[[wiki/entities/balta]] separa [[wiki/concepts/spec-driven-development]] de waterfall: no cascata, uma spec enorme escrita uma vez, no início, por uma pessoa e implementada por outra, "nem preciso dizer que dá totalmente errado"; no SDD, uma spec curta por funcionalidade, iterativa e versionada com branch e pull request. Se mudar a spec custa caro, a funcionalidade está grande demais. [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-introducao]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — qualificação do agile/TDD como risco de deslizar para o tático (Cap. 19)
- [[wiki/sources/agile-is-dead-long-live-agility-dave-thomas]] — o incremental reduzido a quatro passos e uma prática
- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] — tradução revisada do cap. 1; corrige a frase truncada sobre visualizar o design de um sistema grande
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: 3.3, cascata como investimento inicial gigante que não funciona
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — introdução: o design maduro é determinado mais pelas mudanças do que pela concepção inicial
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.2: ágil incremental como o livro, mas incrementos devem ser abstrações

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: SDD como especificação incremental, não cascata
