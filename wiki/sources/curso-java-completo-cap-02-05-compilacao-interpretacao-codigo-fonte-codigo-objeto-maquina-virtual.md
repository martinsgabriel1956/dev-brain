---
type: source
title: "Compilação, interpretação, código fonte, código objeto, máquina virtual (Curso Java COMPLETO, cap. 02, aula 05)"
aliases: ["Nelio Alves cap 02 aula 05", "compilação interpretação abordagem híbrida Nelio"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [compilador, interpretador, bytecode, maquina-virtual, jvm, clr, modelos-de-execucao, portabilidade, curso, java, lang-managed]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Compilação, interpretação, código fonte, código objeto, máquina virtual (Curso Java COMPLETO, cap. 02, aula 05)

## TL;DR

Aula central do capítulo. [[wiki/concepts/codigo-fonte-e-codigo-objeto|Código fonte]] é o que o programador escreve e não é entendido pela máquina nem pelo sistema operacional. Três [[wiki/concepts/modelos-de-execucao]]:

1. **Compilação** (C, C++): o [[wiki/concepts/compilador]] faz análise léxica e sintática e gera código objeto; um "gerador de código" faz o build e gera o executável. Demo no Code::Blocks: `main.cpp` → `obj/.../main.o` → `bin/.../*.exe`.
2. **Interpretação** (PHP, JavaScript, Python): o interpretador lê o fonte e faz análise e geração de código "sob demanda", traduzindo e executando aos poucos.
3. **Híbrida** (Java, C#): pré-compilação para [[wiki/concepts/bytecode]], que uma [[wiki/concepts/maquina-virtual]] interpreta e executa. Demo no [[wiki/entities/eclipse-ide|Eclipse]]: `src/Main.java` → `bin/Main.class`; no Visual Studio, `Program.cs` → um `.exe` que "não é um `.exe` comum" e aciona o .NET.

Vantagens: compilação dá velocidade e auxílio do compilador antes de rodar; interpretação dá manutenção em produção sem recompilar, linguagens mais expressivas e o mesmo fonte em qualquer plataforma (basta trocar o interpretador). A híbrida pega parte dos dois mundos. Para Java, quem entrega o produto entrega também a JVM.

## Key Claims

- Erro léxico ou sintático aborta a compilação "e o programador é obrigado a corrigir".
- O executável compilado é "específico para cada sistema operacional"; para mudar de SO é preciso recompilar.
- JVM (Java Virtual Machine) executa bytecode Java; "Microsoft .NET Framework" executa o bytecode C#.
- Setas grossas (bem aproveitadas pela híbrida): auxílio do compilador e não recompilar por plataforma. Setas finas (parcialmente): velocidade e manutenção em produção.
- Em camadas: executável → SO → hardware; fonte → interpretador → SO → hardware; fonte → bytecode → máquina virtual → SO → hardware.

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/curso-java-completo-nelio-alves]], [[wiki/entities/java]], [[wiki/entities/eclipse-ide]], [[wiki/entities/microsoft]], [[wiki/entities/php]], [[wiki/entities/javascript]]

## Concepts

- [[wiki/concepts/modelos-de-execucao]], [[wiki/concepts/compilador]], [[wiki/concepts/codigo-fonte-e-codigo-objeto]], [[wiki/concepts/bytecode]], [[wiki/concepts/maquina-virtual]], [[wiki/concepts/clr-e-garbage-collector]], [[wiki/concepts/pipeline-de-compilacao]], [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]], [[wiki/concepts/linguagem-c]]

## Precisões e tensões com a wiki

- **O "gerador de código" é o linker:** o compilador termina na própria fase de geração de código, que já produz o objeto `[skill: cs-fundamentals]`. Juntar `main.o` com as bibliotecas num `.exe` é **ligação** (*linking*), a quarta fase do GCC em [[wiki/concepts/pipeline-de-compilacao]]. O "Build and Run" do Code::Blocks chama compilador e linker.
- **"Interpretado" é implementação, não linguagem.** Das três linguagens que Nelio chama de interpretadas, nenhuma é interpretação pura hoje: o CPython compila para bytecode (`.pyc`) e roda numa VM ([[wiki/concepts/compilador]]); o V8 interpreta bytecode e compila JIT ([[wiki/concepts/compilador]], seção V8); o PHP compila para opcodes, guarda no OPcache e tem JIT desde o 8.0 `[external]` (https://www.php.net/releases/8.0/en.php). Na prática, as três estão mais perto da "híbrida".
- **A JVM não só interpreta:** o HotSpot começa interpretando e compila JIT os trechos quentes para código nativo `[skill: cs-fundamentals]`. A "geração de código sob demanda" que Nelio descreve na VM é, em essência, o JIT. Por isso a velocidade, seta fina no slide, chega perto da nativa nos *hot paths*, com custo de aquecimento.
- **".NET Framework" não é a máquina virtual:** a VM é a CLR, e o bytecode se chama CIL (ou IL) ([[wiki/concepts/clr-e-garbage-collector]]). O .NET Framework é a plataforma só de Windows; o .NET atual (ex-.NET Core, 5+) é multiplataforma `[external]`.
- **Entregar a JVM junto:** desde o Java 11 a Oracle não distribui mais um JRE separado; o caminho é empacotar um runtime enxuto com `jlink` ou um instalador com `jpackage` `[external]` (https://openjdk.org/jeps/392). O GraalVM `native-image` compila Java AOT para binário nativo, sem JVM em tempo de execução `[skill: cs-fundamentals]`.
- **Expressividade não vem da interpretação:** é decisão de design da linguagem. Haskell, Scala e Kotlin são compiladas e expressivas (inferência). A associação vem de as linguagens de script populares serem ao mesmo tempo dinâmicas, concisas e interpretadas.
- **O auxílio do compilador vai além do léxico e do sintático:** o que o `javac` mais pega são erros de tipo, na análise semântica que o curso não cita. Ver [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]].
- **Específico por SO e por arquitetura:** o executável depende também da CPU (x86-64 × ARM), não só do sistema operacional ([[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]]).
- **Concorda com a wiki:** a tabela compilador × interpretador e a seção "meio-termo: bytecode + VM" de [[wiki/concepts/compilador]] dizem o mesmo que os três diagramas da aula.

## Continuação

- Slides do capítulo: [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
