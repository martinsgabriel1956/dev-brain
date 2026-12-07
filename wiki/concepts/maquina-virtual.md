---
type: concept
title: "Máquina virtual (de processo)"
aliases: ["máquina virtual", "VM", "JVM", "Java Virtual Machine", "process virtual machine", "runtime"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 6
tags: [maquina-virtual, jvm, clr, bytecode, java, portabilidade, fundamentos, lang-managed]
skill: cs-fundamentals
status: stub
---

# Máquina virtual (de processo)

Software que executa [[wiki/concepts/bytecode]]: interpreta, gera código sob demanda e roda o programa. É específica do sistema operacional; o bytecode, não. Para rodar em outro SO, troca-se a máquina virtual ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]).

Não confundir com a VM de sistema (VirtualBox, KVM, instâncias de nuvem), que emula uma máquina inteira para um sistema operacional convidado `[external]`.

## As duas do curso

- **JVM** (Java Virtual Machine): executa o bytecode Java (`.class`). Quem entrega um produto Java entrega também a JVM.
- **.NET:** o curso diz "Microsoft .NET Framework"; a máquina virtual em si é a CLR ([[wiki/concepts/clr-e-garbage-collector]]).

## Precisões

- **JIT:** a JVM HotSpot não só interpreta; compila para nativo os trechos quentes durante a execução, com custo de aquecimento `[skill: cs-fundamentals]`. A CLR faz o mesmo.
- **Distribuição hoje:** sem JRE avulso desde o Java 11; empacota-se um runtime com `jlink`/`jpackage`, ou se dispensa a VM com GraalVM `native-image` (AOT) `[external]` / `[skill: cs-fundamentals]`.
- Também gerenciam memória (coletor de lixo), outra razão para existirem além da portabilidade.

## Relações

- [[wiki/concepts/modelos-de-execucao]]: a abordagem híbrida.
- [[wiki/entities/java]]: a linguagem do curso, que depende da JVM.
- [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]]: o problema que a VM resolve de outro jeito que C.

## No cap. 03 do curso

A JVM é "necessária para executar sistemas em Java" e precisa estar no computador do cliente; o diagrama mostra uma JVM por SO sobre o mesmo bytecode ([[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]). A divisão JVM × JRE × JDK ficou em [[wiki/concepts/jdk-jre-jvm]]; o funcionamento do JIT (interpretação, C1, C2, aquecimento), em [[wiki/concepts/compilacao-jit]].

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: JVM, .NET, camadas, entrega
- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: quarta necessidade, "no caso do Java"
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]: JVM por SO, JIT
- [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]: ambiente de execução × kit de desenvolvimento
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
