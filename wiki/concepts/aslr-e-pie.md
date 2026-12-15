---
type: concept
title: "ASLR e PIE"
aliases: ["ASLR", "address space layout randomization", "PIE", "position independent executable", "no-pie"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 1
tags: [seguranca, memoria, linux, linker, aslr, pie, lang-systems]
skill: lang-systems
status: draft
---

# ASLR e PIE

- **ASLR** (*address space layout randomization*): o sistema operacional carrega partes do processo em endereços diferentes a cada execução. Quem descobre um endereço útil para um ataque não pode contar com ele na próxima vez ([[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]).
- **PIE** (*position independent executable*): executável que funciona em qualquer endereço. É o que permite ao ASLR mover também o **código** do programa.

## O que muda sem PIE

No Linux, o ASLR sorteia a base do `mmap`, a pilha e, no modo completo, o heap. O início do código só é sorteado em binários PIE ([external](https://docs.kernel.org/admin-guide/sysctl/kernel.html#randomize-va-space)). Com `-no-pie`, portanto, a proteção fica parcial, não some.

## O erro de link do vídeo

Com `lea rsi, [hello_str]`, o `gcc` recusa gerar um PIE, porque a instrução guarda um endereço absoluto. Há duas saídas, ambas testadas neste ingest:

| Saída | Comando ou código | Efeito |
|---|---|---|
| Desligar PIE (vídeo) | `gcc -nostdlib -no-pie` | Funciona, com código em endereço fixo |
| Endereço relativo | `lea rsi, [rip + hello_str]` | Funciona como PIE, sem perder a proteção |

A explicação do vídeo, de que a seção `.data` não pode existir num PIE, não procede: no segundo caso ela continua lá.

## Limites

ASLR dificulta a exploração, mas não corrige a falha. Um vazamento de endereço pode anular o sorteio `[external, não verificado nesta sessão]`. A causa se trata com [[wiki/concepts/memory-safety]].

## Relacionados

[[wiki/concepts/memoria-virtual]] · [[wiki/concepts/object-file]] · [[wiki/concepts/toolchain]]

## Key sources

- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: erro de PIE ao ligar o hello world e explicação de ASLR
