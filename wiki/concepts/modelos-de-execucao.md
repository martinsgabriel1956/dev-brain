---
type: concept
title: "Modelos de execução: compilação, interpretação e abordagem híbrida"
aliases: ["compilado vs interpretado", "linguagem compilada", "linguagem interpretada", "abordagem híbrida", "interpretador", "AOT vs interpretado vs JIT"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 5
tags: [compilador, interpretador, bytecode, maquina-virtual, jit, portabilidade, fundamentos, lang-managed]
skill: cs-fundamentals
status: draft
---

# Modelos de execução: compilação, interpretação e abordagem híbrida

Três caminhos do [[wiki/concepts/codigo-fonte-e-codigo-objeto|código fonte]] até a execução ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]):

| Modelo | Caminho | Exemplos do curso |
|---|---|---|
| **Compilação** | fonte → [[wiki/concepts/compilador]] (léxica + sintática) → objeto → build → executável → SO | C, C++ |
| **Interpretação** | fonte → interpretador (análise + geração de código **sob demanda**) → execução | PHP, JavaScript, Python, Ruby |
| **Híbrida** | fonte → pré-compilação → [[wiki/concepts/bytecode]] → [[wiki/concepts/maquina-virtual]] (geração de código sob demanda) → execução | Java (JVM), C# (.NET) |

## Trade-offs (segundo o curso)

- **Compilação:** velocidade (tudo feito antes) e auxílio do compilador antes de rodar.
- **Interpretação:** manutenção em produção trocando arquivos sem recompilar; expressividade; mesmo fonte em qualquer SO, trocando o interpretador.
- **Híbrida:** fica bem com o auxílio do compilador e a portabilidade (o bytecode roda em qualquer SO com VM); fica em parte com velocidade e flexibilidade.

O executável compilado é específico do sistema operacional (e da CPU: [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]]); para mudar de plataforma, recompila-se.

## A visão da skill `[skill: cs-fundamentals]`

A classificação atual é **AOT × interpretado × JIT**:

- **AOT** (*ahead of time*): código de máquina antes da execução. Go, Rust, C/C++, Zig.
- **Interpretado:** um runtime lê e executa; portável, início rápido, ~10 a 100 vezes mais lento. CPython, Ruby MRI, Lua.
- **JIT:** começa interpretando, mede os trechos quentes e os compila para nativo em tempo de execução, com custo de aquecimento. JVM HotSpot, V8, .NET CLR, LuaJIT.

A "abordagem híbrida" do curso é o JIT sobre bytecode. E "interpretado" descreve a **implementação**, não a linguagem: o CPython compila para bytecode, o V8 compila JIT ([[wiki/concepts/compilador]]), o PHP tem OPcache e JIT desde o 8.0 `[external]`; o Java tem compilação AOT com GraalVM `native-image`.

## Relações

- [[wiki/concepts/compilador]]: pipeline e seção "meio-termo: bytecode + VM".
- [[wiki/concepts/pipeline-de-compilacao]]: as fases do caminho compilado (pré-processamento, compilação, montagem, ligação).
- [[wiki/concepts/transpilador]]: fonte para fonte, outro caminho.
- [[wiki/concepts/clr-e-garbage-collector]]: a VM do .NET.

## No cap. 03 do curso

O mesmo quadro, agora com diagramas por SO e código em C++, PHP e Java ([[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]). A aula acrescenta dois argumentos ([[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]):

- Compiladas são "muito menos suscetíveis a bugs" porque o compilador verifica tipos; interpretadas teriam "tipagem mais fraca". **Tensão:** tipagem estática × dinâmica é eixo da linguagem, não do modelo de execução (TypeScript é estático e transpilado; Python é dinâmico e forte).
- A híbrida tem "vantagens dos dois mundos"; o passo da VM é a [[wiki/concepts/compilacao-jit]], que na verdade convive com interpretação.

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: os três modelos, vantagens, camadas
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]: diagramas e quadro de setas
- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: gerador de código ou máquina virtual, "dependendo do caso"
- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]: diagramas por SO, tipagem × modelo (tensão)
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]: código C++/PHP/Java e o modelo de execução com JIT
