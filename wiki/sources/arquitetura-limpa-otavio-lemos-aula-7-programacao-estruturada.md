---
type: source
title: "Programação Estruturada (curso de Otávio Lemos, aula 7)"
aliases: ["Aula 7 - Programação Estruturada", "Dijkstra e o goto", "testes como falseabilidade", "decomposição funcional"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [clean-architecture, programacao-estruturada, goto, dijkstra, decomposicao-funcional, testes, falseabilidade, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-02
---

# Programação Estruturada (curso de Otávio Lemos, aula 7)

## TL;DR

Oitava aula do curso de [[wiki/entities/otavio-lemos]], seguindo o cap. 4 de *Clean Architecture* ([[wiki/entities/uncle-bob]], "Structured Programming"). [[wiki/entities/edsger-dijkstra]] quis provar programas como Euclides prova teoremas, e descobriu que o `goto` indiscriminado impedia dividir o programa em partes prováveis. Böhm e Jacopini tinham mostrado que sequência, seleção e iteração bastam para qualquer programa, e esses eram justamente os fáceis de provar: nasce a [[wiki/concepts/programacao-estruturada]], com a carta "Go To Statement Considered Harmful" (1968). As provas nunca vieram; ficou a ciência no lugar da matemática: testes não provam que o código está certo, só falham em provar que está errado. A decomposição funcional em unidades falsificáveis é o que a arquitetura reaproveita em escala maior.

## Key Claims

**Claim:** Dijkstra (nascido em 1930) entrou em 1952, aos 21 anos, no Centro de Matemática de Amsterdam, como um dos primeiros programadores da Holanda; escolheu programação em vez de física teórica "por ser um maior desafio intelectual". No casamento, "programador" não foi aceito como profissão e ele registrou "físico teórico".
**Evidence:** Fala da aula; mesmas anedotas do cap. 4. O ano do casamento saiu garbled ("primeiro 953"); `[external]` foi 1957.
**Confidence:** alta.

**Claim:** A abordagem inicial de Dijkstra era matemática: provar cada algoritmo, sistema correto por construção, hierarquia de teoremas e corolários. Programas com `goto` resistiam a ser divididos e provados; os "bons usos" do `goto` correspondiam a seleções e laços.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Böhm e Jacopini provaram que todo programa pode ser escrito com sequência, seleção (`if/else`) e iteração; Dijkstra percebeu que essas estruturas eram as que tornavam o programa provável. Em 1968, a carta à *Communications of the ACM* "Go To Statement Considered Harmful" gerou réplicas, mas o `goto` indiscriminado sumiu das linguagens.
**Evidence:** Fala da aula. `[external]` O artigo de Böhm e Jacopini é de 1966 (CACM); o título da carta foi dado pelo editor, Niklaus Wirth, como já registra [[wiki/entities/edsger-dijkstra]].
**Confidence:** alta.

**Claim:** A programação estruturada permite decomposição funcional: problema grande → funções de alto nível → funções de baixo nível, recursivamente, cada uma escrita só com as estruturas de controle restritas.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** As provas formais "nunca vieram". O que ficou foi o método científico: uma sentença científica é falsificável, e falhar em mostrá-la falsa aumenta a confiança sem provar nada. Testes fazem o mesmo com o código: "a gente faz testes para aumentar confiança de que aquele módulo está correto".
**Evidence:** Fala da aula; segue "Tests show the presence, not the absence, of bugs" do cap. 4. A falseabilidade é de Karl Popper, não citado na aula `[external]`.
**Confidence:** alta.

**Claim:** O valor da programação estruturada hoje é criar unidades falsificáveis (testáveis); arquitetos buscam componentes testáveis com disciplinas parecidas em nível mais alto.
**Evidence:** Fala da aula, fechando o cap. 4.
**Confidence:** alta como tese do livro.

## Precisões e tensões com a wiki

1. **Mesma carta, outra leitura.** [[wiki/concepts/code-espaguete]] e [[wiki/sources/codigo-espaguete-wikipedia]] leem a carta de Dijkstra como argumento de legibilidade. Aqui o argumento é de provabilidade: o `goto` atrapalha a prova, não só a leitura.
2. **Teste como falsificação.** Conecta com [[wiki/concepts/provar-que-corrigiu]] e [[wiki/concepts/tdd]]: um teste verde não prova correção, só sobrevive a uma tentativa de refutação.
3. **Decomposição funcional ≠ arquitetura.** [[wiki/concepts/decomposicao-de-problemas]] trata decomposição como técnica de raciocínio; Martin avisa no mesmo capítulo que ela é o tijolo, não o prédio. A arquitetura vem nas aulas seguintes.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 4
- [[wiki/entities/edsger-dijkstra]]: pai da programação estruturada

## Concepts

- [[wiki/concepts/programacao-estruturada]]: o paradigma (criado neste ingest)
- [[wiki/concepts/paradigmas-de-programacao]]: estruturada como restrição sobre o desvio de controle direto
- [[wiki/concepts/fluxo-de-controle]]: sequência, seleção, iteração
- [[wiki/concepts/code-espaguete]]: o problema que o `goto` gerava
- [[wiki/concepts/decomposicao-de-problemas]]: decomposição funcional
- [[wiki/concepts/tdd]]: testes como falsificação

## Open Questions

- Trechos ambíguos (ver o log): "primeiro 953", "utilizassem a tia" (talvez "lemas"/"postulados"), "nunca vieram de Pantera" (provável "de fato, era").

## Raw quotes

- "ele disse que escolheu programação por ser um maior desafio intelectual"
- "o software [é] como a ciência, que é dirigido pela falseabilidade"
- "a gente faz testes para aumentar confiança de que aquele módulo está correto"

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste]] — aula seguinte do curso: dublês de teste (extra)
