---
type: concept
title: "Máquina de Turing"
aliases: ["Turing machine", "máquina de turing", "modelo de Turing", "tabela de transição"]
date_created: 2026-08-07
date_updated: 2026-12-02
source_count: 5
tags: [cs-fundamentals, teoria-da-computacao, maquina-de-turing, computabilidade, automatos]
skill: cs-fundamentals
status: stub
---

# Máquina de Turing

Modelo teórico de computação proposto por **[[wiki/entities/alan-turing|Alan Turing]] em 1936**. É um dos modelos fundamentais da teoria da computação e serve para definir **o que pode ser computado** e como.

## Os componentes

- **Fita infinita** dividida em células. Cada célula armazena um símbolo de um conjunto finito (por exemplo, `0` ou `1`).
- **Cabeça de leitura/escrita** que passa sobre a fita: pode ler o símbolo da célula atual, escrever um novo símbolo, e se mover para a célula adjacente à esquerda ou à direita.
- **Tabela de transição** — conjunto finito de regras que rege o funcionamento. A regra é escolhida a partir de dois inputs: o **símbolo lido** e o **estado atual** da máquina. Ela determina três saídas: o novo símbolo a escrever, a direção do movimento e o novo estado.

Exemplo de regras:

```
se (estado=A, lê 0) → escreve 1, move direita, vai para estado B
se (estado=A, lê 1) → não altera,  move esquerda, permanece em A
```

## Por que importa

A força do modelo está na combinação de **simplicidade** e **poder**. Apesar de trivialmente simples, a máquina de Turing consegue representar **qualquer algoritmo computável**: tudo que um computador moderno computa também pode ser computado por uma máquina de Turing (à custa de uma tabela de transição enorme e uma fita gigantesca, mas é possível). Não há definição de computador mais completa, e ela permanece válida até hoje — é a referência para se raciocinar sobre os **limites da computação**.

Na hierarquia de Chomsky, a máquina de Turing corresponde às gramáticas irrestritas — reconhece qualquer linguagem computável, o topo do poder expressivo. `[skill: cs-fundamentals — references/computation-theory.md]`

## Turing-completude e a tese de Church-Turing

Uma linguagem é dita **Turing-completa** quando, dado tempo e memória suficientes, consegue computar tudo aquilo que é computável — ou seja, tem o mesmo poder expressivo de uma máquina de Turing. A [[wiki/concepts/church-turing-thesis|tese de Church-Turing]] estabelece que a máquina de Turing e o **lambda calculus** de [[wiki/entities/alonso-church|Alonso Church]] são computacionalmente equivalentes — dois modelos independentes com exatamente o mesmo poder. Praticamente toda linguagem de programação de propósito geral usada no mercado é Turing-completa, o que tem uma consequência prática direta: [[wiki/concepts/recursao|todo algoritmo recursivo pode ser convertido em iterativo, e vice-versa]] — ver [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]].

## Relação com outros conceitos

- [[wiki/concepts/determinismo-vs-nao-determinismo]] — a máquina de Turing tem variantes determinística (uma ação por estado/símbolo) e não-determinística (várias ações)
- [[wiki/concepts/complexidade-computacional]] — as classes de complexidade são definidas em termos do que máquinas de Turing (determinísticas e não) resolvem e em quanto tempo/espaço
- [[wiki/concepts/sistema-binario-bit-byte]] — a fita opera sobre símbolos de um alfabeto finito, tipicamente 0 e 1
- [[wiki/concepts/finite-state-machine]] — FSM é um modelo de autômato mais fraco (memória finita, sem fita) do mesmo campo da teoria da computação; [[wiki/concepts/maquina-de-estados-ui]] é uma de suas aplicações (a de UI)
- [[wiki/concepts/church-turing-thesis]] — equivalência formal entre máquina de Turing e lambda calculus
- [[wiki/concepts/recursao]] — recursão e iteração são intercambiáveis em qualquer linguagem Turing-completa

## Key sources

- [[wiki/sources/conceitos-que-regem-a-computacao-bits-turing-complexidade]] — definição via fita infinita, cabeça de leitura/escrita e tabela de transição; argumento de que representa tudo que é computável
- [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]] — Turing-completude e tese de Church-Turing como base formal para a equivalência recursão/iteração
- [[wiki/sources/o-que-e-uma-finite-state-machine]] — introduz FSM (a aplicação de Game Design do autômato finito) via exemplos de Pac-Man e HFSM
- [[wiki/sources/historia-do-captcha-do-teste-de-turing-ao-turnstile]] — distinção: o [[wiki/concepts/teste-de-turing]] (1950, base do CAPTCHA) não é a máquina de Turing (1936)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: resposta de 1936 ao Entscheidungsproblem, ao lado do cálculo lambda
