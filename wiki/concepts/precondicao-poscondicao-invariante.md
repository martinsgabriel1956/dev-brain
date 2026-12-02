---
type: concept
title: "Pré-condição, Pós-condição e Invariante"
aliases: ["precondition", "postcondition", "invariant", "pré-condições", "pós-condições", "invariantes"]
date_created: 2026-09-23
date_updated: 2026-12-02
source_count: 3
tags: [design-by-contract, pre-condicao, pos-condicao, invariante, asserção]
skill: tech-mentor-backend
status: draft
---

## TL;DR

Os três componentes de um contrato em [[wiki/concepts/design-by-contract]]. [[wiki/sources/design-by-contract-video]]

| Parte | O que é | Quem responde |
|---|---|---|
| **Pré-condição** | O que deve ser verdade **antes** de chamar a rotina (requisitos). Rotina nunca deve ser chamada se violada | **Chamador** passa bons dados |
| **Pós-condição** | O que a rotina **garante** após executar; implica que ela sempre termina (sem laço infinito) | **Rotina** |
| **Invariante** | Sempre verdadeira do ponto de vista do chamador; pode ser quebrada **durante** a execução, mas restaurada ao final | Rotina/classe |

## Exemplo (depósito)

- Pré: `quantia > 0` e conta aberta → senão, exceção/asserção falha.
- Pós: transação registrada no sistema.

[[wiki/sources/design-by-contract-video]]

## Conexões

- Invariante ↔ proteção de estado válido em [[wiki/concepts/encapsulamento]] (ver [[wiki/sources/encapsulamento-proteger-estado-invalido]]).
- Invariante ↔ propriedade em [[wiki/concepts/property-based-testing]].
- Violação ↔ [[wiki/concepts/excecao-vs-erro]].

## Pré-condições e invariantes em comentários (Ousterhout, cap. 13)

[[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] põe os dois no comentário. Pré-condições no comentário de interface do método (13.5), com o conselho de minimizá-las; exemplos: um método que precisa ser chamado antes, a lista ordenada da busca binária. Invariantes no comentário da variável (13.3): "esta lista sempre contém pelo menos uma entrada". Aqui são documentação para quem lê, não asserções verificadas como em [[wiki/concepts/design-by-contract]].

## Key Sources

- [[wiki/sources/design-by-contract-video]]

## Key Sources (adição 2026-10-09)

- [[wiki/sources/cqrs-quando-faz-sentido-cqs-bernardo-lobato]] — mesmo autor ([[wiki/entities/bertrand-meyer]]) do [[wiki/concepts/cqs]]; invariantes de domínio são o que o write model protege
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.3 e 13.5: invariantes no comentário da variável, pré-condições no da interface
