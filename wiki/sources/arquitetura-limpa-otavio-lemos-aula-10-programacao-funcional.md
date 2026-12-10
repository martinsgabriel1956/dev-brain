---
type: source
title: "Programação Funcional (curso de Otávio Lemos, aula 10)"
aliases: ["Aula 10 - Programação Funcional", "programação funcional segundo Uncle Bob", "imutabilidade e concorrência", "segregação de mutabilidade"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, programacao-funcional, imutabilidade, concorrencia, race-condition, deadlock, clojure, segregacao-de-mutabilidade, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# Programação Funcional (curso de Otávio Lemos, aula 10)

## TL;DR

Aula 10 do curso de [[wiki/entities/otavio-lemos]]. Segue o cap. 6 de *Clean Architecture* ([[wiki/entities/uncle-bob]], "Functional Programming") e fecha a sequência dos três paradigmas. Os princípios da [[wiki/concepts/programacao-funcional]] vêm do cálculo lambda dos anos 30, de antes da máquina de Turing. O exemplo é o do livro: imprimir os quadrados dos 25 primeiros inteiros. Em Java, um laço muda a variável `i` a cada volta. Em [[wiki/entities/clojure]], `println`, `take`, `map` e `range` são funções aplicadas a uma lista infinita, e nenhuma variável muda. A [[wiki/concepts/imutabilidade]] interessa à arquitetura por causa da [[wiki/concepts/concorrencia]]: [[wiki/concepts/race-condition|race conditions]], [[wiki/concepts/deadlock|deadlocks]], semáforos e locks só existem porque há variáveis mutáveis. A saída proposta é a [[wiki/concepts/segregacao-de-mutabilidade]]: componentes imutáveis separados dos mutáveis, e estes protegidos por transactional memory. Em linguagem não funcional, buscar o máximo de imutabilidade possível. Fecho: os três paradigmas disciplinam o desvio de controle direto, o indireto e a atribuição. Desde Turing, o software continua sendo sequência, seleção, iteração e indireção.

## Key Claims

**Claim:** A programação funcional é anterior à própria programação: seus princípios vêm do cálculo lambda dos anos 1930, de antes da máquina de Turing.
**Evidence:** Fala da aula; retoma a aula 5 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]).
**Confidence:** alta. `[external]` Church publicou o cálculo lambda aplicado ao Entscheidungsproblem em 1936, meses antes do artigo de Turing; ver [[wiki/concepts/church-turing-thesis]] e [[wiki/entities/alonso-church]].

**Claim:** Em Java, imprimir os quadrados dos 25 primeiros inteiros pede um laço com uma variável contadora `i`, de 0 a 24, que muda de valor a cada volta. Em Clojure, o mesmo programa é uma composição de funções que se lê de trás para frente: pega a lista infinita de inteiros (`range`), calcula o quadrado de cada um (`map` com a função anônima `fn`), pega os 25 primeiros (`take`) e imprime (`println`). Chamar uma função em Clojure é pôr o nome dela entre parênteses.
**Evidence:** Fala da aula sobre os slides; é o exemplo do cap. 6.
**Confidence:** alta para a ideia. A legenda estragou os nomes das funções (ver log). `[external]` Recuperado do livro, o código é `(println (take 25 (map (fn [x] (* x x)) (range))))`.

**Claim:** A diferença essencial é que no programa funcional as variáveis não variam. Não há mudança de estado.
**Evidence:** "as variáveis não variam".
**Confidence:** alta.

**Claim:** O impacto na arquitetura é a concorrência. Race conditions acontecem quando uma parte do sistema altera uma variável que outra está usando, e daí vem toda a teoria de deadlock, semáforos e locks. Com imutabilidade, não há condições de concorrência e o sistema pode ter concorrência "sem problema".
**Evidence:** Fala da aula.
**Confidence:** alta como leitura de Martin, que diz que todos esses problemas vêm de variáveis mutáveis. A frase "sem problema" exagera (ver tensões).

**Claim:** Martin sugere separar componentes imutáveis, escritos em estilo funcional, dos mutáveis. Na medida do possível, usar transactional memory, um esquema parecido com o das transações de banco relacional. Em Clojure, isso se faz com variáveis do tipo átomo.
**Evidence:** Fala da aula; é a seção "Segregation of Mutability" do cap. 6.
**Confidence:** média. A aula não usa o nome da técnica. Os átomos do Clojure não são a STM da linguagem (ver tensões).

**Claim:** Em linguagem não funcional, procure o máximo de imutabilidade na arquitetura e use os recursos funcionais que a linguagem oferece. A imutabilidade não será perfeita, mas a maior parte do sistema será imutável. É a recomendação da aula para quem quer arquitetura limpa.
**Evidence:** Fala da aula; um trecho sobre qual linguagem usar ficou ilegível na legenda.
**Confidence:** alta para a recomendação.

**Claim:** Resumo dos três [[wiki/concepts/paradigmas-de-programacao|paradigmas]]: a [[wiki/concepts/programacao-estruturada|estruturada]] disciplina o desvio de controle direto, a [[wiki/concepts/programacao-orientada-a-objetos|OO]] o desvio de controle indireto e a funcional a atribuição de variáveis. A programação não mudou muito desde [[wiki/entities/alan-turing|Turing]]: os programas continuam feitos de sequência, seleção, iteração e indireção, "nada mais, nada menos".
**Evidence:** Fala da aula, no fecho da Parte II do livro. A legenda perdeu o "não" de "não mudou" e a palavra "seleção"; os dois foram restituídos entre colchetes.
**Confidence:** alta.

## Precisões e tensões com a wiki

1. **"Concorrência sem problema" é forte demais.** Imutabilidade elimina corridas sobre dados compartilhados, mas a parte mutável que sobra (banco, filas, estado de sessão) continua sujeita a race conditions e deadlocks. Por isso mesmo Martin isola essa parte ([[wiki/concepts/segregacao-de-mutabilidade]]). [[wiki/concepts/race-condition]] e [[wiki/concepts/deadlock]] trazem casos de banco e de rede em que a linguagem não muda nada, como o [[wiki/concepts/toctou]] de saque duplicado.
2. **Átomo não é STM.** `[external]` No Clojure, `atom` faz atualização atômica de uma única referência, por compare-and-swap ([clojure.org/reference/atoms](https://clojure.org/reference/atoms)). A software transactional memory da linguagem são as `ref` dentro de `dosync`, que coordenam várias referências numa transação ([clojure.org/reference/refs](https://clojure.org/reference/refs)). O livro usa o átomo como exemplo da ideia geral de proteger a parte mutável. A aula diz que isso é "possível utilizando variáveis do tipo átomos", o que vale para uma variável só.
3. **O resto do cap. 6 ficou fora da aula.** `[external]` O livro segue para event sourcing: guardar as transações em vez do estado, com o estado atual derivado delas, o que leva a imutabilidade ao extremo. A wiki tem esse lado em [[wiki/concepts/event-sourcing]] e em [[wiki/concepts/programacao-funcional]] (`estado_atual = reduce(eventos, estado_inicial)`).
4. **Encaixe com a aula 6.** Lá, a funcional entrava pelo interesse de gerenciar dados ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]). Aqui o argumento é outro: concorrência. A segregação de mutabilidade é onde os dois se encontram.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 6
- [[wiki/entities/clojure]]: a linguagem do exemplo
- [[wiki/entities/alan-turing]]: marco do fecho ("desde Turing, nada mudou")

## Concepts

- [[wiki/concepts/programacao-funcional]]: o paradigma, pelo exemplo
- [[wiki/concepts/imutabilidade]]: "as variáveis não variam"
- [[wiki/concepts/concorrencia]], [[wiki/concepts/race-condition]], [[wiki/concepts/deadlock]]: os problemas que a imutabilidade tira
- [[wiki/concepts/segregacao-de-mutabilidade]]: imutáveis separados dos mutáveis (criado neste ingest)
- [[wiki/concepts/paradigmas-de-programacao]]: o resumo dos três
- [[wiki/concepts/clean-architecture]]: a recomendação de deixar a arquitetura o mais imutável possível

## Open Questions

- Um trecho sobre qual linguagem usar ficou ilegível na legenda: "utilizando bastante Spirit. Eu já vi escrito já traz muita liberdade programação funcional". Talvez fale de JavaScript. Ver o log.

## Raw quotes

- "as variáveis não variam"
- "quando você tem imutabilidade, você não tem esse problema"
- "a maior parte do nosso sistema é imutável"
- "sequência e [seleção,] iteração e indireção. Nada mais, nada menos"
