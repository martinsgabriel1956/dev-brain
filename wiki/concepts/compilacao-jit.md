---
type: concept
title: "Compilação just-in-time (JIT)"
aliases: ["JIT", "just-in-time", "compilação JIT", "compilador JIT", "HotSpot JIT", "C1 e C2"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 2
tags: [jit, jvm, compilador, bytecode, performance, fundamentos, lang-managed]
skill: lang-managed
status: draft
---

# Compilação just-in-time (JIT)

Compilar para código de máquina **durante a execução**, em vez de antes (AOT) ou nunca (interpretação pura). No curso, é o passo da JVM entre o [[wiki/concepts/bytecode]] e o código de máquina, "mais rápido que a interpretação" ([[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]], [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]).

## Como a JVM HotSpot faz `[skill: lang-managed]` `[skill: cs-fundamentals]`

1. **Interpreta** o bytecode no começo; o programa já roda, devagar.
2. **Perfila:** conta chamadas e laços para achar os métodos "quentes".
3. **C1** (compilador cliente) compila rápido, com poucas otimizações.
4. **C2** (compilador servidor) recompila os mais quentes com otimizações agressivas (inlining, eliminação de checagens), usando o perfil coletado.
5. **Desotimiza** se uma suposição cai (ex.: aparece uma subclasse nova) e volta a interpretar aquele trecho.

Isso é a *compilação em camadas* (tiered compilation). Consequência prática: o **aquecimento** (warm-up). Um serviço Java é mais lento nos primeiros segundos ou minutos e depois pode superar código AOT, porque otimiza com dados reais de execução.

## Precisão sobre o curso

A fala diz que "esse processo de executar o bytecode é chamado de compilação just-in-time". Mais exato: executar o bytecode é interpretar **e** compilar JIT os trechos quentes. A wiki já registrava isso em [[wiki/concepts/maquina-virtual]] e [[wiki/concepts/modelos-de-execucao]].

## Alternativas e complementos

- **AOT com GraalVM `native-image`:** sem JIT, início instantâneo, pico de throughput menor ([[wiki/concepts/modelos-de-execucao]]).
- **Project Leyden** (JDK 24 e 25: JEPs 483, 514, 515): grava classes carregadas e perfis de uma execução de treino para encurtar o aquecimento, sem deixar de ser JVM `[external]` (https://openjdk.org/projects/jdk/25/).
- Outros JITs: V8 (JavaScript), CLR (.NET, [[wiki/concepts/clr-e-garbage-collector]]), PyPy, LuaJIT, PHP 8.

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
