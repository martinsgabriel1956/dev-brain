---
type: concept
title: "Código fonte e código objeto"
aliases: ["código fonte", "código objeto", "source code", "object code", "arquivo .o", "código executável"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 3
tags: [compilador, codigo-fonte, codigo-objeto, fundamentos]
skill: cs-fundamentals
status: stub
---

# Código fonte e código objeto

- **Código fonte:** o que o programador escreve, na [[wiki/concepts/linguagem-de-programacao]]. Não é entendido pelo computador nem pelo sistema operacional; precisa ser convertido.
- **Código objeto:** o resultado da compilação, depois das análises léxica e sintática. Em C/C++ é o arquivo `.o` (ou `.obj`), ainda não executável sozinho.
- **Código executável:** o objeto ligado num programa que o sistema operacional roda (`.exe` no Windows).
- **[[wiki/concepts/bytecode]]:** o nome do código objeto na abordagem híbrida (Java, C#), executado por uma [[wiki/concepts/maquina-virtual]].

Fonte: [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]].

## Na prática (demos do curso)

| | Fonte | Objeto | Executável |
|---|---|---|---|
| C++ no Code::Blocks | `main.cpp` | `obj/.../main.o` | `bin/.../*.exe` |
| Java no Eclipse | `src/Main.java` | `bin/Main.class` (bytecode) | roda na JVM |
| C# no Visual Studio | `Program.cs` | `bin/.../*.exe` com IL | roda na CLR |

## Precisão

O passo objeto → executável é a **ligação** (*linking*), que o curso chama de "gerador de código"; na teoria, geração de código é a última fase do próprio [[wiki/concepts/compilador]] `[skill: cs-fundamentals]`. Ver [[wiki/concepts/pipeline-de-compilacao]].

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: definições e demos
- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: o compilador transforma fonte em objeto
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]: "tipos de código"
