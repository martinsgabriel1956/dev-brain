---
type: concept
title: "Entscheidungsproblem (problema da decisão)"
aliases: ["problema da decisão", "decision problem", "programa de Hilbert", "decidibilidade", "indecidibilidade"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
tags: [cs-fundamentals, teoria-da-computacao, historia-da-computacao, logica, decidibilidade]
skill: tech-mentor-backend
status: stub
---

# Entscheidungsproblem

O terceiro dos problemas que David Hilbert propôs em 1928 (Congresso Internacional de Matemáticos, Bolonha), junto com completude e consistência: existe um algoritmo que diga, para qualquer sentença, se ela é universalmente válida a partir dos axiomas?

- **Completude e consistência:** Gödel respondeu não aos dois `[external]` (incompletude, 1931).
- **Decisão:** em 1936, Alonzo Church ([[wiki/entities/alonso-church]], cálculo lambda) e [[wiki/entities/alan-turing]] ([[wiki/concepts/maquina-de-turing]]) provaram, independentemente, que não existe tal algoritmo. Turing mostrou que os dois modelos são equivalentes: a [[wiki/concepts/church-turing-thesis]].

O cálculo lambda de Church é a raiz da [[wiki/concepts/programacao-funcional]]; a máquina de Turing, do modelo de computador que se seguiu ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]).

`[external]` A aula chama o problema de "problema da parada". São distintos: Turing provou que o problema da parada é indecidível e daí derivou a resposta negativa ao *Entscheidungsproblem*.

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: Hilbert, Gödel, Church e Turing como origem da computação
