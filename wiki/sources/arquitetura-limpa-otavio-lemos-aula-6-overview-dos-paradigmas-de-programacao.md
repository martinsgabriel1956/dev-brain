---
type: source
title: "Overview dos Paradigmas de Programação (curso de Otávio Lemos, aula 6)"
aliases: ["Aula 6 - Overview dos paradigmas de programação", "paradigmas como restrições", "três paradigmas", "não dá para tirar mais nada"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [clean-architecture, paradigmas-de-programacao, programacao-estruturada, programacao-orientada-a-objetos, programacao-funcional, polimorfismo, goto, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-02
---

# Overview dos Paradigmas de Programação (curso de Otávio Lemos, aula 6)

## TL;DR

Sétima aula do curso de Arquitetura Limpa de [[wiki/entities/otavio-lemos]], seguindo o cap. 3 de *Clean Architecture* ([[wiki/entities/uncle-bob]], "Paradigm Overview"). Os três [[wiki/concepts/paradigmas-de-programacao|paradigmas]] são **restrições**, não capacidades novas: a [[wiki/concepts/programacao-estruturada]] disciplina o desvio de controle direto (tira o `goto`), a [[wiki/concepts/programacao-orientada-a-objetos]] disciplina o desvio de controle indireto (tira o ponteiro para função manual, via [[wiki/concepts/polimorfismo]]) e a [[wiki/concepts/programacao-funcional]] disciplina a atribuição (tira a mutação). Foram descobertos na ordem funcional → OO → estruturada e adotados na ordem inversa, todos entre o fim dos anos 50 e o início dos 70; nenhum outro surgiu depois, talvez porque "não dá para tirar mais nada". Cada um casa com um interesse da arquitetura: função, separação de componentes e gerenciamento de dados.

## Key Claims

**Claim:** Paradigmas não dão poder novo ao programador; cada um retira uma capacidade e impõe uma disciplina.
**Evidence:** Fala da aula, que segue o cap. 3. `[external]` Martin: "each of the paradigms removes capabilities from the programmer. None of them adds new capabilities" ([O'Reilly, cap. 3](https://www.oreilly.com/library/view/clean-architecture-a/9780134494272/ch3.xhtml)).
**Confidence:** alta como leitura de Martin.

**Claim:** Estruturada: disciplina sobre o desvio de controle direto. `if`, `while` e `for` também "pulam", mas de forma disciplinada; o `goto` indiscriminado gera programa macarrônico.
**Evidence:** Fala da aula; a limitação teórica do `goto` fica para a aula 7 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]).
**Confidence:** alta.

**Claim:** OO: disciplina sobre o desvio de controle indireto. Exemplo: interface `Veículo` com `frear`, implementada por avião, carro e cavalo; quem chama `frear` num `Veículo` não sabe qual implementação roda. Antes, o mesmo efeito vinha de ponteiros para função atribuídos à mão; a OO amarra a escolha ao nome do método e ao tipo do objeto.
**Evidence:** Fala da aula.
**Confidence:** alta; detalhado na aula 9 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]).

**Claim:** Funcional: disciplina sobre a atribuição. Vem do cálculo lambda de Alonzo Church (1936) e, como linguagem, do Lisp de John McCarthy (1958); o fundamento é a imutabilidade.
**Evidence:** Fala da aula, mesmas datas do cap. 3.
**Confidence:** alta.

**Claim:** Os três surgiram num intervalo de cerca de 15 anos e nenhum paradigma formal novo apareceu depois; a hipótese de Martin é que não há mais o que tirar.
**Evidence:** Fala da aula.
**Confidence:** média: é a tese do livro. Paradigmas como o lógico (Prolog, 1972) ficam fora da conta de Martin `[external]`.

**Claim:** Ligação com arquitetura: o polimorfismo é o mecanismo para cruzar limites arquiteturais; a funcional disciplina onde ficam e como se acessam os dados; a estruturada é o fundamento algorítmico dos módulos. Os três batem com os três interesses da arquitetura: função, separação de componentes e gerenciamento de dados.
**Evidence:** Fala da aula (com trechos garbled; ver ambíguos no log), que parafraseia o fim do cap. 3.
**Confidence:** alta para o mapeamento; a fala diz "separação de interesses" onde o livro diz *separation of components*.

## Precisões e tensões com a wiki

1. **Restrição, não estilo.** [[wiki/concepts/programacao-funcional]] e [[wiki/concepts/programacao-orientada-a-objetos]] descrevem os paradigmas pelo que eles oferecem (funções puras, objetos com dados e comportamento). A definição de Martin é pelo que eles proíbem. As duas leituras convivem; a de Martin é a que serve à arquitetura.
2. **"Programação procedural" não aparece.** [[wiki/concepts/programacao-procedural]] trata procedural e estruturada juntas; Martin só conta a estruturada como paradigma.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 3
- [[wiki/entities/edsger-dijkstra]]: limitação teórica do `goto`
- [[wiki/entities/alonso-church]]: cálculo lambda (1936)

## Concepts

- [[wiki/concepts/paradigmas-de-programacao]]: paradigmas como restrições (criado neste ingest)
- [[wiki/concepts/programacao-estruturada]]: desvio de controle direto
- [[wiki/concepts/programacao-orientada-a-objetos]]: desvio de controle indireto
- [[wiki/concepts/programacao-funcional]]: atribuição
- [[wiki/concepts/polimorfismo]]: exemplo do `Veículo.frear`
- [[wiki/concepts/fluxo-de-controle]]: direto e indireto
- [[wiki/concepts/imutabilidade]]: fundamento da funcional

## Open Questions

- "para descruzar os limites arquiteturais" e "disciplina da local e acesso a dados" ficaram literais no raw; o sentido vem do livro (*crossing architectural boundaries*, *location of and access to data*).

## Raw quotes

- "programação estruturada impõe disciplina sobre o desvio de controle"
- "a programação orientada [a] objeto é disciplina sobre desvio [de] controle indireto"
- "a programação funcional pode ser entendida como disciplina sobre o uso [de atribuição]"
- "não dá para tirar mais nada, né?"

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]] — aula seguinte do curso: programação estruturada
