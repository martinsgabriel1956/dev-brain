---
type: concept
title: "Raft / Paxos"
aliases: ["raft", "paxos", "consenso distribuído", "quorum consensus"]
date_created: 2026-04-22
date_updated: 2026-12-03
source_count: 4
tags: [sistemas-distribuidos, consenso, raft, paxos, quorum, etcd]
skill: tech-mentor-system-design
status: stub
---

# Raft / Paxos

Algoritmos de consenso distribuído que toleram partições de rede via quorum — diferente de [[wiki/concepts/two-phase-commit]] e [[wiki/concepts/three-phase-commit]].

## Mecanismo Central: Quorum

Uma decisão só avança se a maioria dos nós (quorum) concordar. Partição que isola minoria não consegue avançar — evita [[wiki/concepts/split-brain]].

## Raft vs Paxos

- **Paxos** — original (Lamport, 1989). Correto mas difícil de implementar e entender.
- **Raft** — projetado para ser compreensível. Mais usado em sistemas modernos.

## Uso Real

| Sistema | Algoritmo |
|---|---|
| etcd | Raft |
| CockroachDB | Raft |
| Kafka KRaft | Raft |
| Zookeeper | Zab (variante de Paxos) |
| Google Spanner | Paxos |

## Quando Usar

Para **consenso de liderança** e **replicação de log** com tolerância a partição. Não é um substituto direto para transações de aplicação — para isso, veja [[wiki/concepts/saga-pattern]] e [[wiki/concepts/distributed-transactions]].

## Raft em Ousterhout, cap. 18

Dois exemplos de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] vêm de código de Raft: o `Pair<Integer, Boolean>(currentTerm, false)` e o `RaftClient` que cria threads no construtor. A N.T. lembra que *term* em Raft é o ciclo de eleição e liderança, traduzido como "mandato" ou mantido como "termo". `[external]` Ousterhout é coautor do Raft, com Diego Ongaro ([raft.github.io](https://raft.github.io/)).

## Key Sources

- [[wiki/sources/raft-leader-election]] — Raft é o algoritmo de consenso mais legível e amplamente usado (etcd, CockroachDB, Consul, TiKV). Três papéis: Leader (único, escreve), Follower (replica), Candidate (em eleição). Eleição: timeout...
- [[wiki/sources/3pc]]
- [[wiki/sources/github-2018-cap-pacelc-particao-video]] — leitura forte exige round trip ao quórum (~+0,19 ms no teste local); ver [[wiki/concepts/custo-da-leitura-forte-vs-local]]
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — `Pair` com `currentTerm` e `RaftClient`; N.T. sobre *term* como mandato
