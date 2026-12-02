---
type: source
title: "Breve História da Computação (curso de Otávio Lemos, aula 5)"
aliases: ["Aula 5 - Breve história da computação", "Hilbert, Gödel, Church e Turing", "ordem dos paradigmas"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [clean-architecture, historia-da-computacao, entscheidungsproblem, calculo-lambda, maquina-de-turing, von-neumann, paradigmas-de-programacao, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-02
---

# Breve História da Computação (curso de Otávio Lemos, aula 5)

## TL;DR

Sexta aula do curso de [[wiki/entities/otavio-lemos]]: antes de falar dos [[wiki/concepts/paradigmas-de-programacao|paradigmas]], "os tijolos da arquitetura, que é o código mesmo", um resumo da [[wiki/concepts/historia-da-computacao]]. Hilbert propõe em 1928 três problemas (completude, consistência, decidibilidade); Gödel derruba os dois primeiros; Church (cálculo lambda) e [[wiki/entities/alan-turing|Turing]] ([[wiki/concepts/maquina-de-turing]]) mostram em 1936 que o terceiro, o [[wiki/concepts/entscheidungsproblem]], não tem solução. Depois vêm von Neumann, Grace Hopper (1951), FORTRAN (Backus, 1953/1957), Lisp (McCarthy, 1958), Simula (Nygaard e Dahl, 1966), a carta de Dijkstra (1968) e o Smalltalk (Alan Kay, 1971). Tese da aula: os paradigmas nasceram na ordem funcional → OO → estruturada, o inverso da ordem em que ficaram populares.

## Key Claims

**Claim:** A computação nasceu da matemática. Em 1928, no Congresso Internacional de Matemáticos em Bolonha, David Hilbert propôs três problemas sobre sistemas formais: completude, consistência e decidibilidade (*Entscheidungsproblem*).
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Gödel respondeu negativamente aos dois primeiros: um sistema formal suficientemente forte, se consistente, não é completo.
**Evidence:** Fala da aula; o ano saiu garbled na legenda ("E termina às 6:30"). `[external]` Teoremas da incompletude, 1931.
**Confidence:** alta para o conteúdo; a formulação da aula ("se completa, não é consistente") simplifica o teorema.

**Claim:** Em 1936, Alonzo Church (cálculo lambda) e Alan Turing (máquina de Turing) provaram, cada um, que o problema da decisão é indecidível. Turing, orientando de Church, provou a equivalência dos dois modelos; a máquina ficou mais popular por ser mais intuitiva.
**Evidence:** Fala da aula; a equivalência é a [[wiki/concepts/church-turing-thesis]].
**Confidence:** alta. A aula chama o problema da decisão de "problema da parada"; são problemas distintos, mas Turing provou a indecidibilidade do primeiro via o segundo `[external]`.

**Claim:** Turing "não era somente um matemático puro": construiu máquinas para quebrar códigos na Segunda Guerra (*The Imitation Game*) e por volta de 1945 já programava com laços e condicionais em binário. Von Neumann deu a arquitetura com programa e dados na mesma memória e uma unidade central de processamento.
**Evidence:** Fala da aula.
**Confidence:** alta; ver [[wiki/concepts/arquitetura-de-computadores]].

**Claim:** Linha das linguagens: Grace Hopper e o primeiro compilador (1951); FORTRAN, proposto por John Backus na IBM em 1953 e compilado em 1957; Lisp (*list processor*), de John McCarthy, 1958, influenciado (não derivado) pelo cálculo lambda e considerado a primeira linguagem funcional; Simula, de Nygaard e Dahl (1966), primeira OO; carta de Dijkstra (1968); Smalltalk, de Alan Kay, na Xerox PARC (1971), primeira puramente OO.
**Evidence:** Fala da aula, com nomes recuperados de legenda muito garbled (ver o log).
**Confidence:** média para as datas como ditas: `[external]` o Simula 67 costuma ser datado em 1967, e o Smalltalk-71/72 em 1972.

**Claim:** A ordem de descoberta é funcional (1958) → OO (1966) → estruturada (1968), inversa à ordem de adoção; a funcional só ganhou uso amplo recentemente.
**Evidence:** "a programação funcional veio antes da programação orientada objeto, que veio antes da programação estruturada".
**Confidence:** alta como leitura de Martin (cap. 3); o cálculo lambda (1936) é anterior até aos computadores.

## Precisões e tensões com a wiki

1. **Datas que divergem.** O Simula aparece como 1966 aqui; [[wiki/concepts/programacao-orientada-a-objetos]] e a tradição usam Simula 67. Diferença pequena, mas aparece nos dois lados da conta "OO antes da estruturada".
2. **Complementa [[wiki/concepts/historia-da-computacao]].** A página da wiki vai do hardware (geração por geração); esta aula vai da lógica matemática às linguagens. As duas se encontram em von Neumann e no [[wiki/concepts/compilador]].

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/alan-turing]]: máquina de Turing, Enigma, programação em binário
- [[wiki/entities/alonso-church]]: cálculo lambda, orientador de Turing
- [[wiki/entities/grace-hopper]]: primeiro compilador (1951)
- [[wiki/entities/edsger-dijkstra]]: carta de 1968
- [[wiki/entities/alan-kay]]: Smalltalk (1971)

## Concepts

- [[wiki/concepts/historia-da-computacao]]: a linha do tempo da aula
- [[wiki/concepts/entscheidungsproblem]]: o problema da decisão de Hilbert (criado neste ingest)
- [[wiki/concepts/church-turing-thesis]]: equivalência entre cálculo lambda e máquina de Turing
- [[wiki/concepts/maquina-de-turing]]
- [[wiki/concepts/arquitetura-de-computadores]]: arquitetura de von Neumann
- [[wiki/concepts/compilador]]: Hopper e FORTRAN
- [[wiki/concepts/paradigmas-de-programacao]]: a ordem invertida

## Open Questions

- Legenda muito garbled em nomes e datas (cerca de 30 correções de confiança média); trechos literais: "E termina às 6:30" (provável 1931), "com Simula, como ligar pedal" (talvez Simula 67), "Esse problema da parada".

## Raw quotes

- "a nossa discussão de arquitetura de software vai começar [com] os tijolos da arquitetura, que é o código mesmo"
- "jogaram um balde de água fria [no] empreendimento do David Hilbert"
- "a programação funcional veio antes da programação orientada objeto, que veio antes da programação estruturada"

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]] — aula seguinte do curso: overview dos paradigmas
