---
type: concept
title: "Bytecode"
aliases: ["código pré-compilado", ".class", "CIL", "IL", "MSIL", "código intermediário"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 4
tags: [bytecode, compilador, maquina-virtual, jvm, java, fundamentos, jit, lang-managed]
skill: cs-fundamentals
status: stub
---

# Bytecode

Código objeto da abordagem híbrida: o fonte passa por uma pré-compilação (análise léxica e sintática) e vira um código intermediário, que uma [[wiki/concepts/maquina-virtual]] executa em vez de um executável nativo ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]).

- **Java:** `Main.java` → `javac` → `Main.class`, executado pela JVM.
- **C#:** `Program.cs` → um `.exe` que "não é um `.exe` comum": carrega IL (CIL) e aciona a CLR ([[wiki/concepts/clr-e-garbage-collector]]).

## Por que existe

Portabilidade: o mesmo bytecode roda em qualquer sistema com a VM certa, sem recompilar. Bytecode é sequencial e compacto, mais rápido de executar do que percorrer uma AST e mais simples de implementar do que um backend nativo por CPU ([[wiki/concepts/compilador]]). É uma forma de IR: a skill põe o bytecode da JVM no passo "IR generation" do pipeline `[skill: cs-fundamentals]`.

## Não é só Java e C#

CPython (`.pyc`), Lua e o V8 (Ignition) também geram bytecode internamente; a diferença é que o bytecode não é o artefato que se distribui ([[wiki/concepts/modelos-de-execucao]]).

## No cap. 03 do curso

O slide chama o bytecode de "platform agnostic": um único artefato e uma JVM por SO (Windows, macOS, Linux). Na aula, é uma "representação intermediária do código, já compilada, já garantida que está correta do ponto de vista sintático", que a JVM executa por [[wiki/concepts/compilacao-jit]] ([[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]], [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]). Precisão: o `javac` checa também tipos, e a JVM roda o *bytecode verifier* ao carregar cada `.class` `[external]`.

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]: "platform agnostic", executado por JIT
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]: diagrama do modelo de execução
