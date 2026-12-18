---
type: concept
title: "Getters e Setters (métodos de acesso)"
aliases: ["getters e setters", "getFoo setFoo", "accessor methods", "métodos de acesso", "getters and setters", "métodos getter e setter"]
date_created: 2026-12-03
date_updated: 2026-12-17
source_count: 3
tags: [design, ousterhout, poo, java, encapsulamento, ocultamento-de-informacao, modulo-raso]
skill: tech-mentor-backend
status: draft
---

# Getters e Setters (métodos de acesso)

Par de métodos associados a uma variável de instância: `getFoo` devolve o valor atual, `setFoo` o altera. Padrão popular na comunidade Java. Esta página trata o padrão de design; a sintaxe de propriedades de acesso do JavaScript (`get`/`set`) está em [[wiki/concepts/getter-e-setter-javascript]].

## O argumento a favor

Eles permitem pôr lógica na leitura ou escrita (atualizar valores relacionados, notificar *listeners*, impor restrições) mais tarde, sem mudar a interface ([[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]], 19.6).

## A crítica de Ousterhout (19.6)

- Se for expor uma variável, getter e setter são melhores que campo público. Mas o ideal é **não expor**: variável exposta é implementação visível, o que viola o [[wiki/concepts/ocultamento-de-informacao]] e aumenta a interface.
- São métodos rasos, em geral de uma linha: poluem a interface sem dar funcionalidade ([[wiki/concepts/modulo-profundo]]).
- O uso excessivo em Java vem de tratar o padrão como bom por definição; mesma crítica que a 19.5 faz aos [[wiki/concepts/design-patterns]].
- O cap. 5 já tinha dito que `private` com getter e setter públicos deixa a variável "tão exposta quanto se fosse pública" ([[wiki/concepts/encapsulamento]]). É um dos três pontos de discordância explícita com *Clean Code* listados em [[wiki/sources/filosofia-do-design-de-software-livro-completo]].

## Convergências na wiki

- [[wiki/concepts/encapsulamento]]: um `setPrice` que só atribui não protege a invariante; o que protege é o método de comando (`changePrice`). Chega ao mesmo lugar pela regra de negócio.
- [[wiki/concepts/modelo-de-dominio-anemico]]: classe feita só de getters e setters, sem comportamento.

## Nuances

- Em linguagens com propriedades (C#, Kotlin, Python `@property`, JavaScript `get`/`set`), trocar um campo público por acessor não muda quem lê, e o argumento a favor perde força. O de Ousterhout (não expor estado) não depende da sintaxe. Leitura da wiki.
- `[external]` Em código de fronteira (DTOs, serialização, ORMs), acessores costumam ser exigidos pela ferramenta; Java 16+ tem `record` para portadores de dados. O livro não trata esse caso.

## Na mesma lista de Yegor Bugayenko

[[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] põe getters ao lado de anotações, DTOs, classes utilitárias e [[wiki/concepts/mixin-oop|mixins]]: tudo isso, para [[wiki/entities/yegor-bugayenko]], desmonta o objeto e deixa funcionalidade onde ele não vê. Converge com a crítica de Ousterhout acima por outro caminho (pureza OOP em vez de profundidade de módulo).

## Setter como traição (Yegor, 2014)

Em [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]], o setter é recusado pela [[wiki/concepts/imutabilidade]], não pela interface rasa de Ousterhout nem pela invariante: o objeto representa uma entidade, e um `setURL()` o faria passar a representar outra. Três caminhos diferentes para a mesma recusa.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.6: getters e setters como métodos rasos e exposição de implementação
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — getters na mesma família de mixins, DTOs e anotações
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — setter quebra a imutabilidade e a identidade do objeto
