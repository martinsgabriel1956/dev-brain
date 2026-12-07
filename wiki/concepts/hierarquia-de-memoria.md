---
type: concept
title: "Hierarquia de memória"
aliases: ["hierarquia de memória", "memory hierarchy", "funil de memória", "cache de CPU", "cache L1 L2 L3"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 1
tags: [hardware, memoria, cache, cs-fundamentals, performance]
skill: cs-fundamentals
status: stub
---

# Hierarquia de memória

Os vários tipos de memória de um computador, empilhados do maior e mais lento até o menor e mais rápido. Malan desenha isso como um funil ([[wiki/sources/cs50-understanding-technology-hardware]]): os dados entram pela boca larga (o disco) e descem até a [[wiki/concepts/cpu]], no fundo. Quanto mais embaixo, menor, mais rápido e mais caro por byte.

| Nível | Tamanho típico | Latência [skill: cs-fundamentals] | Volátil? |
|---|---|---|---|
| Registradores | 1, 4 ou 8 bytes cada | < 1 ns | sim |
| Cache L1 | KB (32–64 KB por núcleo) | ~1 ns | sim |
| Cache L2 | KB a MB (256 KB–1 MB por núcleo) | ~4 ns | sim |
| Cache L3 | MB (8–64 MB, compartilhado) | ~10–40 ns | sim |
| [[wiki/concepts/memoria-ram\|RAM]] | GB | ~60–100 ns | sim |
| [[wiki/concepts/ssd\|SSD]] NVMe | centenas de GB a TB | ~100 µs | não |
| [[wiki/concepts/hd-disco-rigido\|HD]] | TB | ~10 ms | não |

Os tamanhos de cache seguem a aula. As latências vêm de `hardware-for-engineers.md`. O tamanho dos registradores é o que a aula diz para os de uso geral; registradores vetoriais (SIMD) são maiores.

## Por que existe

Memória rápida é cara e pequena; memória grande é lenta. A hierarquia mantém sempre algo pronto no fundo do funil para que a CPU não espere. O cache não precisa ser grande, só grande o bastante para manter o funil cheio.

A analogia da aula é uma loja de doces: buscar cada doce no estoque, lá no fundo, é lento. Deixar um pouco no balcão (o cache) atende quase todo cliente na hora.

## O que o consumidor controla

Disco e RAM se escolhem na compra: o disco define quanto cabe; a RAM, quantos programas rodam juntos sem fechar nenhum. O cache vem com a CPU e a placa-mãe, e o comprador não tem muito o que escolher.

## Cuidado com o nome

[[wiki/concepts/cache]] usa "L1/L2/L3" para camadas de cache de aplicação (in-process, Redis, CDN). A ideia é a mesma (mais perto = mais rápido = menor), mas são níveis diferentes dos caches de CPU desta página.

## Relações

- [[wiki/concepts/memoria-ram]], [[wiki/concepts/memoria-flash]], [[wiki/concepts/ssd]], [[wiki/concepts/hd-disco-rigido]]: os andares de cima.
- [[wiki/concepts/memoria-virtual]] e [[wiki/concepts/swap]]: o SO usando o disco como extensão da RAM, a um custo de ordens de grandeza.
- [[wiki/concepts/arquitetura-de-computadores]]: registradores e pipeline.
- [[wiki/concepts/storage-tiering]]: a mesma lógica aplicada a armazenamento (hot/warm/cold).

## Key sources

- [[wiki/sources/cs50-understanding-technology-hardware]]: o funil, a loja de doces e os tamanhos de cache lidos no Windows (L1 128 KB, L2 512 KB, L3 4 MB) e no Mac.
