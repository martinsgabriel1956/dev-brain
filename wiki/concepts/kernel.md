---
type: concept
title: "Kernel"
aliases: ["kernel", "núcleo do SO", "kernel mode", "ring 0"]
date_created: 2026-04-22
date_updated: 2026-12-03
source_count: 5
tags: [sistema-operacional, kernel, cs-fundamentals]
skill: cs-fundamentals
status: stable
---

# Kernel

Núcleo do sistema operacional — a parte com acesso total ao hardware. É a fundação sobre a qual tudo o mais roda.

## Responsabilidades

- Gerenciar [[wiki/concepts/processo|processos]] e [[wiki/concepts/thread|threads]]
- Controlar acesso à memória ([[wiki/concepts/memoria-virtual]])
- Implementar o [[wiki/concepts/sistema-de-arquivos]]
- Receber e tratar [[wiki/concepts/interrupcao-de-hardware|interrupções]]
- Expor serviços aos programas via [[wiki/concepts/syscall|syscalls]]
- Controlar dispositivos de hardware

## User mode vs Kernel mode

```
User mode (ring 3):
  → Programas normais rodam aqui
  → Acesso limitado: não pode falar diretamente com hardware
  → Crash afeta só o processo

Kernel mode (ring 0):
  → Kernel roda aqui
  → Acesso total: hardware, memória de qualquer processo
  → Crash = sistema inteiro para (BSOD, kernel panic)
```

A separação é implementada pelo hardware (proteção de rings da CPU). Tentar acessar hardware de user mode gera **General Protection Fault**.

## Por que o kernel panic é fatal

O kernel é a fundação. Não há nada "embaixo" que possa salvá-lo. Se o kernel trava:
- Windows: **BSOD** (Blue Screen of Death)
- Linux: **kernel panic**
- macOS: **kernel panic** (tela cinza)

Programas comuns travam sem afetar o sistema porque rodam em user mode, isolados.

## Tipos de kernel

| Tipo | Característica | Exemplos |
|---|---|---|
| **Monolítico** | Tudo no kernel mode — drivers, FS, rede | Linux, Windows NT |
| **Microkernel** | Só o mínimo no kernel mode — rest em user mode | QNX, seL4 |
| **Híbrido** | Monolítico com elementos de microkernel | macOS (XNU), Windows |

Linux é monolítico mas suporta **módulos de kernel** carregados dinamicamente (drivers, por exemplo).

## Panorama por sistema operacional

Para o contexto de propósito/mercado de cada SO que roda um destes kernels (não só a mecânica interna), ver [[wiki/concepts/windows]], [[wiki/concepts/macos]], [[wiki/concepts/linux]], [[wiki/concepts/unix]] e [[wiki/concepts/bsd]].

## Ver também

- [[wiki/concepts/syscall]] — interface entre user mode e kernel
- [[wiki/concepts/interrupcao-de-hardware]] — kernel recebe e processa interrupções
- [[wiki/concepts/processo]] — kernel cria e gerencia processos
- [[wiki/concepts/memoria-virtual]] — kernel mantém as page tables

## Kernel e a line discipline

[[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]]: cada tecla digitada vai ao kernel e volta (echo) pela [[wiki/concepts/line-discipline]], que também faz buffer/edição de linha antes de entregar dados a um processo; PTY master/slave são arquivos especiais tratados pelo kernel ([[wiki/concepts/pty-pseudoterminal]]).

## Kernel bypass no RAMCloud (Ousterhout, cap. 20)

A 20.1 de [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] conta que o [[wiki/entities/ramcloud]] usou hardware de rede especial para ignorar o kernel e falar direto com o controlador de rede, porque medições mostraram que a rede via kernel seria lenta demais para a latência que o sistema buscava. Cada passagem pelo kernel (troca de modo, cópias) custa; numa ida e volta de 10–50 µs no data center, isso pesa. A complexidade foi aceita por haver evidência clara, e a 20.3 chama a decisão de correção fundamental. `[external]` A técnica é conhecida como *kernel bypass* (DPDK, RDMA).

## Key Sources

- [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] — line discipline e PTY como serviços do kernel
- [[wiki/sources/sistema-operacional-por-baixo-dos-panos]]
- [[wiki/sources/como-sistemas-operacionais-funcionam]]
- [[wiki/sources/8-sistemas-operacionais-explicados]] — panorama comparativo de propósito/mercado dos SOs que rodam sobre estes kernels
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — 20.1: *kernel bypass* no RAMCloud como correção fundamental
