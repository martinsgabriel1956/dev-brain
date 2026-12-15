---
type: concept
title: "Assembly"
aliases: ["linguagem de montagem", "assembler", "opcode"]
date_created: 2026-10-05
date_updated: 2026-12-15
source_count: 3
tags: [lang-systems, baixo-nivel, assembly, opcode, cs-fundamentals]
skill: lang-systems
status: stub
---

# Assembly

Representação textual (mnemônicos) das instruções de máquina de uma CPU; cada instrução corresponde diretamente a um **opcode** (os bytes que o processador executa), então assembly e opcode são **intercambiáveis** por montagem/desmontagem — ponto feito em [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]]. Dependente da arquitetura (x86, ARM…), ao contrário de [[wiki/concepts/linguagem-c]], que o [[wiki/concepts/compilador]] traduz para ele.

## Legibilidade (relato de [[wiki/entities/ricardo-albuquerque]])

Possível de inspecionar (device drivers, DLLs sem código-fonte, avaliação de segurança — [[wiki/concepts/engenharia-reversa]]), mas "pouquíssimas pessoas" conseguem; opcode cru é ilegível. Base do argumento em [[wiki/concepts/legibilidade-humana-do-codigo-gerado-por-ia]]. Usos atuais: drivers, kernels, boot, trechos críticos [skill: lang-systems, `c-cpp.md`: "hardware drivers → C/Assembly"].

## Primeiro programa em x86-64 (Linux)

[[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]] monta um hello world sem a biblioteca de C: [[wiki/concepts/registrador-de-cpu|registradores]], `mov`, `lea`, `call`/`jmp` e duas [[wiki/concepts/syscall|syscalls]]. O código testado está na página da fonte.

**Duas sintaxes para as mesmas instruções x86:**

| | Intel | AT&T (padrão do GNU as) |
|---|---|---|
| Ordem | destino, origem | origem, destino |
| Exemplo | `mov rax, 60` | `mov $60, %rax` |

`.intel_syntax noprefix` seleciona a primeira ([external](https://sourceware.org/binutils/docs/as/i386_002dVariations.html)). O vídeo diz que a diretiva marca a "versão humana" da linguagem, mas as duas são.

## Key sources

- [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] — assembly como degrau abaixo do C e relação com opcode
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: hello world em x86-64; registradores, mov, lea, call e jmp

## Key sources (adição 2026-10-14)

- [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]] — assembly como representação mais baixa possível da ISA, sem conceitos abstratos; só portável dentro da mesma família; ainda necessário para registradores fora de memória e troca de contexto ([[wiki/concepts/alto-nivel-vs-baixo-nivel]], [[wiki/concepts/isa-instruction-set-architecture]])
