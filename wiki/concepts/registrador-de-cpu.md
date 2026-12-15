---
type: concept
title: "Registrador de CPU"
aliases: ["registrador", "registradores", "cpu register", "rax", "registradores x86-64"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 1
tags: [cs-fundamentals, lang-systems, cpu, registradores, x86-64, baixo-nivel]
skill: lang-systems
status: draft
---

# Registrador de CPU

Espaço de armazenamento pequeno e nomeado dentro da própria [[wiki/concepts/cpu]]. É onde as instruções trabalham: mover, somar, comparar, fazer operações binárias. Fica no topo da [[wiki/concepts/hierarquia-de-memoria]]. Quais registradores existem é definido pela [[wiki/concepts/isa-instruction-set-architecture|ISA]].

## Nomes e tamanhos no x86-64

| Nome | Tamanho | Origem do nome |
|---|---|---|
| `rax` | 64 bits | `r` de *register* |
| `eax` | 32 bits | `e` de *extended* |
| `ax` | 16 bits | nome original, sem prefixo |
| `al`, `ah` | 8 bits | metade baixa e alta de `ax` `[external]` |

São partes do **mesmo** registrador, não quatro separados. Escrever em `eax` zera os 32 bits de cima de `rax` `[external, não verificado nesta sessão]`.

## Papéis

Segundo [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]], as letras vêm de abreviações (`ax` de *accumulator*, `cx` de *counter*, antes usado em loops), mas hoje a maioria é de uso livre. As exceções são `rsp` (stack pointer) e `rbp` (base pointer); o vídeo os cita na ordem trocada.

"Uso livre" tem um limite: ao chamar uma função, a [[wiki/concepts/calling-convention]] fixa quem leva cada argumento; ao chamar o kernel, a [[wiki/concepts/syscall]] faz o mesmo.

| Registrador | Papel numa syscall Linux x86-64 |
|---|---|
| `rax` | Número da syscall; depois, o valor de retorno |
| `rdi`, `rsi`, `rdx` | 1º, 2º e 3º argumentos |
| `r10`, `r8`, `r9` | 4º, 5º e 6º argumentos |

Fonte da tabela: [external](https://man7.org/linux/man-pages/man2/syscall.2.html).

## Relacionados

[[wiki/concepts/assembly]] · [[wiki/concepts/arquitetura-de-computadores]] · [[wiki/concepts/context-switch]]

## Key sources

- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: nomes, prefixos e uso de `rax`, `rdi`, `rsi` e `rdx`
