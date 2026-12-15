---
type: source
title: "Primeiros passos em assembly x86-64 no Linux: registradores, syscalls e hello world"
aliases: ["hello world em assembly", "codando em assembly em 2024", "assembly x86-64 linux"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/primeiros-passos-em-assembly-x86-64-linux-hello-world.md
source_url: ""
author: "Não identificado (narrador de canal no YouTube com clube de membros; sem nome na transcrição)"
date_published: ""
date_ingested: 2026-12-15
source_count: 0
tags: [assembly, x86-64, linux, registradores, syscall, gcc, linker, pie, aslr, baixo-nivel]
skill: lang-systems
status: draft
---

# Primeiros passos em assembly x86-64 no Linux: registradores, syscalls e hello world

**Formato:** transcrição de vídeo do YouTube de 2024 (legenda automática, PT-BR). O código aparece na tela, não na fala. A versão abaixo foi reconstruída e testada neste ingest.

## TL;DR

O vídeo defende que [[wiki/concepts/assembly]] não é coisa do passado: todo programa acaba em instruções do processador. Depois escreve um programa do zero em x86-64 no Linux, sem a biblioteca padrão de C. O caminho: [[wiki/concepts/registrador-de-cpu|registradores]], `as` gerando um [[wiki/concepts/object-file]], `gcc` como linker, `_start` como entry point, [[wiki/concepts/syscall]] `exit` (60) e depois `write` (1) para o hello world. No fim, um erro de link leva a [[wiki/concepts/aslr-e-pie|PIE e ASLR]]. Fecha com gratidão a quem escreve as [[wiki/concepts/abstracao|abstrações]] que tornam o código portável.

## O programa final

```asm
.global _start
.intel_syntax noprefix

_start:
  call print_hello_world
  jmp exit

print_hello_world:
  mov rax, 1              # syscall write
  mov rdi, 1              # stdout
  lea rsi, [hello_str]    # endereço da string
  mov rdx, 14             # 13 caracteres + \n
  syscall
  ret

exit:
  mov rax, 0x3c           # syscall exit (60)
  mov rdi, 0              # status
  syscall

.section .data
hello_str: .asciz "Hello, World!\n"
```

```
as asm.s -o asm.o
gcc -nostdlib -no-pie -o asm asm.o
./asm; echo $?
```

Testado com GNU as 2.46 e GCC 15.2: imprime `Hello, World!` e sai com 0.

## Key Claims

1. **Todo software acaba em assembly, então "todo mundo usa".** Evidência: argumento. Confiança: alta, se lido como "instrução de máquina"; o autor reconhece a diferença. → [[wiki/concepts/assembly]]
2. **Cada arquitetura tem seu próprio assembly.** Confiança: alta. → [[wiki/concepts/isa-instruction-set-architecture]]
3. **Entender o hardware ajuda a escrever código mais rápido em qualquer linguagem.** Evidência: opinião, sem exemplo. Confiança: média.
4. **Prefixo do registrador indica o tamanho:** `rax` 64 bits, `eax` 32, `ax` 16. Confiança: alta. → [[wiki/concepts/registrador-de-cpu]]
5. **`as` traduz o texto em `.o`, e o `.o` ainda precisa virar executável.** Mesmo um arquivo vazio gera um `.o` com conteúdo. → [[wiki/concepts/object-file]], [[wiki/concepts/toolchain]]
6. **`gcc` sem `-nostdlib` falha com "múltiplas definições de `_start`".** Reproduzido: o `_start` do programa colide com o do `Scrt1.o`. Confiança: alta.
7. **Programa sem `exit` termina em segmentation fault.** Reproduzido com `_start` vazio: status 139. Confiança: alta.
8. **Syscall é número em `rax`, argumentos em outros registradores, instrução `syscall`.** `exit` é 60 e `write` é 1, como na tabela do kernel ([external](https://github.com/torvalds/linux/blob/master/arch/x86/entry/syscalls/syscall_64.tbl)). → [[wiki/concepts/syscall]]
9. **`call` volta ao ponto de chamada; `jmp` entrega o controle e não volta.** Confiança: alta. → [[wiki/concepts/calling-convention]]
10. **ASLR muda os endereços a cada execução e dificulta ataques de memória.** Confiança: alta. → [[wiki/concepts/aslr-e-pie]]
11. **Outro sistema ou arquitetura exige outro código.** Confiança: alta. → [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]]

## Entities

GCC, GNU as, Tsoding (inspiração; nome inferido do áudio "sodin"), Google (dona da tabela de syscalls usada), sem página tocada.

## Concepts

[[wiki/concepts/assembly]] · [[wiki/concepts/registrador-de-cpu]] · [[wiki/concepts/syscall]] · [[wiki/concepts/aslr-e-pie]] · [[wiki/concepts/object-file]] · [[wiki/concepts/toolchain]] · [[wiki/concepts/pipeline-de-compilacao]] · [[wiki/concepts/calling-convention]] · [[wiki/concepts/isa-instruction-set-architecture]] · [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]] · [[wiki/concepts/alto-nivel-vs-baixo-nivel]] · [[wiki/concepts/abstracao]] · [[wiki/concepts/memoria-virtual]] · [[wiki/concepts/memory-safety]] · [[wiki/concepts/arquitetura-de-computadores]] · [[wiki/concepts/linux]]

## Divergências e confiança

- **`.intel_syntax` não quer dizer "versão humana da linguagem".** Ela troca a sintaxe AT&T, padrão do GNU as, pela Intel. As duas são texto para humanos ([external](https://sourceware.org/binutils/docs/as/i386_002dVariations.html)).
- **"O primeiro argumento é sempre o destino" só vale na sintaxe Intel.** Na AT&T a ordem é inversa: `mov $60, %rax`. Testado: funciona.
- **O `%` não é exigência geral.** `noprefix` diz ao montador que os nomes dos registradores vêm sem ele. Sem essa opção, o teste repetiu o erro do vídeo, "ambiguous operand size for `mov`".
- **A mensagem do primeiro erro mudou.** O vídeo mostra "too many memory references for mov"; o GNU as 2.46 diz "operand type mismatch for `mov`".
- **O erro de PIE não proíbe a seção `.data`.** O problema é o endereço absoluto em `[hello_str]` (relocação `R_X86_64_32S`). Com `lea rsi, [rip + hello_str]`, o mesmo programa liga e roda como PIE, sem `-no-pie`. Testado. Essa é a correção melhor: mantém o código em endereço aleatório.
- **`rsp` e `rbp` saíram trocados na fala:** `rsp` é o stack pointer e `rbp` é o base pointer.
- **Faltou na lista de registradores:** os de 8 bits (`al`, `ah`) e `r8` a `r15`.
- **"GCC compila o arquivo":** aqui ele só chama o linker; quem montou foi o `as`.
- **Numeração dos argumentos:** o vídeo chama `rsi` de "argumento um", contando a partir do zero. Para a syscall, `rdi` é o primeiro, `rsi` o segundo e `rdx` o terceiro ([external](https://man7.org/linux/man-pages/man2/syscall.2.html)).
- **Promessa não cumprida no vídeo:** o loop anunciado no começo ficou num vídeo só para membros.

## Open Questions

- Quanto o conhecimento de assembly melhora de fato o código em JavaScript ou Python? O vídeo afirma, mas não mostra um caso.
- Como seria o for loop (`cmp` e salto condicional)? Está no vídeo de membros, fora desta fonte.

## Raw quotes worth keeping

- "Olha só: nossa primeira segmentation fault em assembly."
