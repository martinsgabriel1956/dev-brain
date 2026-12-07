---
type: concept
title: "Bytecode"
aliases: ["código pré-compilado", ".class", "CIL", "IL", "MSIL", "código intermediário"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 2
tags: [bytecode, compilador, maquina-virtual, jvm, java, fundamentos]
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

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
