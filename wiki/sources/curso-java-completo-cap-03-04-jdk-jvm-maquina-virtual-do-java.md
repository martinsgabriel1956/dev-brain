---
type: source
title: "JDK/JVM: máquina virtual do Java (Curso Java COMPLETO, cap. 03, aula 04)"
aliases: ["Nelio Alves cap 03 aula 04", "JVM máquina virtual Java aula"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, jvm, jdk, bytecode, jit, compilador, interpretador, portabilidade, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# JDK/JVM: máquina virtual do Java (Curso Java COMPLETO, cap. 03, aula 04)

## TL;DR

A JVM ([[wiki/concepts/jdk-jre-jvm]], [[wiki/concepts/maquina-virtual]]) é necessária para rodar sistemas Java, na máquina do desenvolvedor e na do cliente. [[wiki/entities/nelio-alves]] retoma os três [[wiki/concepts/modelos-de-execucao]] do cap. 02 com diagramas por SO: compilado (C++: um compilador e um executável por plataforma, rápido, mas com adaptações ao portar), interpretado (PHP: um interpretador por plataforma, mesmo código, mais lento e com tipagem "mais fraca") e híbrido (Java: um [[wiki/concepts/bytecode]] único, "platform agnostic", e uma JVM por SO). O bytecode é executado pela [[wiki/concepts/compilacao-jit|compilação just-in-time]], "muito mais rápida que a interpretação".

## Key Claims

- O cliente precisa ter a JVM instalada para rodar o aplicativo Java.
- Compiladas: C, C++; interpretadas: PHP, JavaScript; pré-compiladas + máquina virtual: Java, C#.
- Compilada: código específico rodando direto sobre o SO, por isso rápido; portar pode exigir alterações, "um débito técnico".
- Interpretada: análise e geração do executável "no momento que você está executando", por isso mais lenta; mais flexível em portabilidade e manutenção.
- Compilada é "muito menos suscetível a bugs" porque o compilador verifica tipos; interpretadas são "mais difíceis de programar" por tipagem mais fraca.
- Híbrida pega "vantagens dos dois mundos": verificação de tipos na pré-compilação e o mesmo bytecode em qualquer JVM.
- O bytecode é "representação intermediária" já verificada; executá-lo é a compilação JIT.

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/java]], [[wiki/entities/php]], [[wiki/entities/javascript]]

## Concepts

- [[wiki/concepts/jdk-jre-jvm]], [[wiki/concepts/maquina-virtual]], [[wiki/concepts/modelos-de-execucao]], [[wiki/concepts/bytecode]], [[wiki/concepts/compilacao-jit]], [[wiki/concepts/compilador]], [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]]

## Precisões e tensões com a wiki

- **Título "JDK/JVM", mas a fala só trata da JVM.** A distinção JDK (kit com `javac`) × JRE × JVM fica em [[wiki/concepts/jdk-jre-jvm]].
- **JIT não é "executar o bytecode":** a JVM HotSpot começa **interpretando** o bytecode e compila para código nativo só os métodos quentes (compiladores C1 e C2, em camadas). Interpretação e JIT convivem ([[wiki/concepts/compilacao-jit]]) `[skill: lang-managed]` `[skill: cs-fundamentals]`. O "muito mais rápido" vale para o código já aquecido.
- **Tipagem não é modelo de execução:** "interpretada = tipagem mais fraca" mistura dois eixos. Tipagem estática × dinâmica é propriedade da linguagem (TypeScript compila e é estático; Python é dinâmico mas forte). A wiki já registra que "interpretado descreve a implementação" ([[wiki/concepts/modelos-de-execucao]]).
- **"Interpretadas: PHP, JavaScript":** mesma ressalva do cap. 02; V8 compila JS com JIT e PHP 8 tem JIT `[external]`.
- **Bytecode "correto sintaticamente":** o `javac` também faz checagem de tipos (semântica), e a JVM ainda roda o *bytecode verifier* ao carregar a classe, porque `.class` pode vir de fora `[external]`.
- **"Instalar a JVM no cliente":** desde o Java 11 não há JRE avulso da Oracle; empacota-se um runtime com `jlink`/`jpackage` (já anotado em [[wiki/concepts/maquina-virtual]]).

## Continuação

- [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]
- Cap. anterior, mesmo tema: [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
