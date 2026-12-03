---
type: concept
title: "Thread"
aliases: ["thread", "linha de execução", "worker thread", "multithreading"]
date_created: 2026-04-22
date_updated: 2026-12-03
source_count: 9
tags: [sistema-operacional, concorrência, thread, cs-fundamentals]
skill: cs-fundamentals
status: stable
---

# Thread

Unidade de execução dentro de um processo. Permite que um único processo faça várias coisas ao mesmo tempo (ex: navegador renderizando página, tocando vídeo e respondendo ao teclado simultaneamente).

## Características

- Tem sua própria **pilha de execução** (stack)
- Compartilha **memória** com todas as outras threads do mesmo processo
- Agendada pelo kernel (diferente de coroutines, que são agendadas no espaço do usuário)

## Processo vs Thread

```
Processo: empresa nova no prédio
  → sala própria, contrato próprio, tudo separado

Thread: funcionário novo na mesma empresa
  → usa os mesmos recursos (sala, impressora, memória)
```

| | Processo | Thread |
|---|---|---|
| Memória | Espaço separado | Compartilhada |
| Isolamento | Alto — crash não afeta outros | Baixo — crash derruba processo |
| Custo de criação | Alto (~1MB stack, syscall) | Médio (~8KB–1MB stack) |
| Comunicação | IPC (pipes, sockets) | Direto via memória compartilhada |
| Context switch | Mais caro (TLB flush) | Menos caro |

## O Preço da Memória Compartilhada

Se duas threads modificam o mesmo estado ao mesmo tempo, o resultado é imprevisível — **race condition**. A solução é sincronização via [[wiki/concepts/mutex]] ou outros mecanismos.

## Deadlock

Quando thread A espera thread B que espera thread A → ambas bloqueadas para sempre. Ver [[wiki/concepts/deadlock]].

## Alternativas

- **Coroutines / async-await**: concorrência cooperativa no espaço do usuário, custo mínimo (~2-8KB), ideal para I/O-bound
- **Processos**: isolamento máximo, custo alto, para workloads não-confiáveis

## Worker Threads em Node.js: escape para trabalho CPU-bound

Node.js roda sua [[wiki/concepts/event-loop-performance-js|main thread]] como single thread: um processador de JavaScript por processo, executando uma operação por vez. Isso funciona bem porque a maior parte do trabalho de servidor é I/O-bound (delegável ao sistema operacional sem ocupar a thread). Mas trabalho **CPU-bound** de verdade — parse de payload grande, criptografia, e notavelmente renderização SSR complexa (ver [[wiki/concepts/renderizacao-ssr-vs-csr]]) — segura a main thread inteira e bloqueia toda requisição nova até terminar.

A saída é mover esse trabalho para uma **worker thread**: uma thread separada dentro do mesmo processo, com memória compartilhada eficiente via `SharedArrayBuffer`, que processa o trabalho pesado e devolve o resultado — deixando a thread principal livre para continuar atendendo. Isso é distinto de **Cluster** (múltiplos processos, cada um com seu próprio event loop, usado para escalar entre CPUs) e de **Child Process** (processo isolado via IPC, para isolamento total ou scripts externos que podem falhar sem derrubar o processo principal).

## Ver também

- [[wiki/concepts/processo]] — container que abriga as threads
- [[wiki/concepts/deadlock]] — bloqueio mútuo entre threads
- [[wiki/concepts/mutex]] — mecanismo de sincronização
- [[wiki/concepts/escalonador]] — como o kernel agenda threads e processos
- [[wiki/concepts/event-loop-performance-js]] — por que Node.js precisa de worker threads para trabalho CPU-bound
- [[wiki/concepts/renderizacao-ssr-vs-csr]] — SSR pesado como caso concreto de trabalho CPU-bound que se beneficia de worker threads

## "Node é single thread" (JStack)

Em [[wiki/sources/jstack-como-funciona-o-nodejs]]: "single thread, [...] apenas uma Call Stack, [...] apenas uma coisa por vez". Vale para o JavaScript do usuário; o processo tem as 4 threads do [[wiki/concepts/thread-pool]] da libuv, threads do V8 e, se quiser, worker threads.

## Thread principal × thread do compositor (FrontPUSH, otimização aula 07)

Em [[wiki/sources/frontpush-otimizacao-de-animacoes-pipeline-renderizacao-transform-opacity-compositor]], a thread principal "é mais importante" e "passa na frente" do compositor, interrompendo as animações. Está invertido: as threads não têm prioridade uma sobre a outra, e a vantagem do compositor é continuar animando `transform`/`opacity` mesmo com a principal ocupada. O JS fica na principal porque mexe no DOM, não por importância; trabalho pesado vai para Web Workers.

## "O JavaScript trabalha somente com uma thread" (JavaScript Ninja, semana 21)

Em [[wiki/sources/javascript-ninja-sync-vs-async]], num processador de quatro cores, "num desses cores" roda o JavaScript; por ser uma thread, um comando demorado bloqueia a página. A imagem do núcleo fixo é didática (o SO move a thread entre núcleos, e o navegador tem outras threads: rede, compositor, GPU). A aula também põe o event loop numa "segunda thread"; ele roda na thread principal da página, e paralelismo de JavaScript só com Web Workers.

## Threads que sobrevivem ao `main` (Ousterhout, cap. 18)

A 18.2 de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] usa threads como exemplo de código que viola expectativas: o `main` de uma aplicação Java termina com `new RaftClient(...)`, cujo construtor cria threads que continuam depois que a thread principal acaba. `[external]` A JVM só encerra quando todas as threads não-*daemon* terminam. O livro pede documentar no construtor e no fim do `main` ([[wiki/concepts/codigo-obvio]]).

## Key Sources

- [[wiki/sources/sistema-operacional-por-baixo-dos-panos]]
- [[wiki/sources/como-sistemas-operacionais-funcionam]]
- [[wiki/sources/10-conceitos-fundamentais-computacao]]
- [[wiki/sources/node-single-thread-ssr-bloqueio-event-loop]] — worker threads como uma das três soluções (junto de chunking e filas) para SSR CPU-bound travando o event loop; distinção worker threads vs. cluster vs. child process calibrada com `references/nodejs-core.md` da skill `lang-dynamic`
- [[wiki/sources/jstack-como-funciona-o-nodejs]]: single thread = uma call stack; o processo tem outras threads
- [[wiki/sources/frontpush-otimizacao-de-animacoes-pipeline-renderizacao-transform-opacity-compositor]]: FrontPUSH, otimização aula 07: compositor não é interrompido pela principal
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: JS numa thread só; o event loop não é uma segunda thread
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: loop síncrono bloqueia a thread principal (o tempo era do console.log)
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — 18.2: construtor do `RaftClient` cria threads que mantêm a aplicação viva depois do `main`
