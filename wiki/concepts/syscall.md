---
type: concept
title: "Syscall"
aliases: ["syscall", "system call", "chamada de sistema", "chamada ao kernel"]
date_created: 2026-04-22
date_updated: 2026-12-15
source_count: 3
tags: [sistema-operacional, kernel, cs-fundamentals]
skill: cs-fundamentals
status: stable
---

# Syscall (Chamada de Sistema)

Interface pela qual programas em user mode pedem serviços ao [[wiki/concepts/kernel]]. Nenhum programa acessa hardware diretamente — tudo passa pelo kernel via syscall.

## Por que existe

Sem syscalls, qualquer programa poderia acessar qualquer parte do disco, memória de outros processos ou hardware — seria um caos de segurança.

A separação user mode / kernel mode garante que programas só façam o que o SO permite.

## Como funciona

```
Programa (user mode):
  fd = open("arquivo.txt", O_RDONLY)  ← syscall

  1. CPU salva estado do programa
  2. CPU troca de user mode para kernel mode (software interrupt / trap)
  3. Kernel executa a operação (abre o arquivo, verifica permissões)
  4. Kernel retorna resultado para o programa
  5. CPU volta para user mode
  6. Programa recebe o file descriptor
```

## Exemplos comuns

| Syscall | O que faz |
|---|---|
| `open()` | Abre um arquivo |
| `read()` | Lê dados de um file descriptor |
| `write()` | Escreve dados |
| `fork()` | Cria um novo processo (clone do atual) |
| `exec()` | Substitui processo atual por novo programa |
| `mmap()` | Mapeia arquivo ou memória |
| `socket()` | Cria socket de rede |
| `exit()` | Termina processo |

## Custo

Syscall tem overhead — troca de modo (user → kernel → user) custa dezenas a centenas de nanosegundos. Por isso bibliotecas de alto nível fazem **buffering**: acumulam várias escritas pequenas e fazem uma syscall grande ao invés de uma syscall por byte.

## Ver também

- [[wiki/concepts/kernel]] — recebe e executa as syscalls
- [[wiki/concepts/interrupcao-de-hardware]] — syscall usa mecanismo similar (software interrupt/trap)
- [[wiki/concepts/processo]] — contexto em que a syscall é feita

## Uma syscall em assembly (Linux x86-64)

Em [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]], sem biblioteca no meio, dá para ver o que `write()` e `exit()` fazem:

```asm
mov rax, 1             # número: write
mov rdi, 1             # 1º argumento: file descriptor (stdout)
lea rsi, [hello_str]   # 2º: endereço dos dados
mov rdx, 14            # 3º: quantidade de bytes
syscall
```

`exit` é o número 60, com o status em `rdi`. Sem ele, o processador segue executando o que vier depois do programa; no teste, isso terminou em segmentation fault. Os números mudam entre arquiteturas ([external](https://man7.org/linux/man-pages/man2/syscall.2.html)).

## Key Sources

- [[wiki/sources/sistema-operacional-por-baixo-dos-panos]]
- [[wiki/sources/como-sistemas-operacionais-funcionam]]
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: `write` (1) e `exit` (60) chamadas direto, com argumentos em registradores
