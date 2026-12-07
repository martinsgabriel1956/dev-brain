---
type: concept
title: "JDK, JRE e JVM"
aliases: ["JDK", "JRE", "JVM", "Java Development Kit", "Java Runtime Environment", "kit de desenvolvimento Java", "ambiente de execução Java"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 5
tags: [java, jdk, jre, jvm, ferramentas, lang-managed]
skill: lang-managed
status: draft
---

# JDK, JRE e JVM

Três camadas da plataforma [[wiki/entities/java]], uma dentro da outra:

| Sigla | O que é | Quem precisa |
|---|---|---|
| **JVM** (Java Virtual Machine) | A [[wiki/concepts/maquina-virtual]] que carrega, verifica e executa [[wiki/concepts/bytecode]] (interpretação + [[wiki/concepts/compilacao-jit|JIT]]), com coletor de lixo | Todo mundo que roda Java |
| **JRE** (Java Runtime Environment) | JVM + bibliotecas padrão (a API) | Quem só **executa** |
| **JDK** (Java Development Kit) | JRE + ferramentas: `javac`, `java`, `jar`, `javadoc`, `jlink`, `jshell`, depurador | Quem **desenvolve** |

O curso diz o mesmo em linguagem de plataforma: quem roda instala "o ambiente de execução"; quem programa instala "o kit de desenvolvimento Java, com esse ambiente, com essa API" ([[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]). A JVM é "necessária para executar sistemas Java", inclusive no computador do cliente ([[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]).

## Precisões

- **Não existe mais JRE avulso** da Oracle desde o Java 11. Para distribuir, empacota-se um runtime enxuto com `jlink` (que só funciona bem com [[wiki/concepts/modulo-java-jpms|módulos]]) ou um instalador com `jpackage` `[external]`. Alguns fornecedores (Temurin) ainda publicam pacotes "JRE".
- **Vários JDKs:** Oracle JDK, OpenJDK builds, Eclipse Temurin, Amazon Corretto, Azul Zulu. Todos saem do mesmo código OpenJDK; diferem em licença e suporte ([[wiki/concepts/lts-long-term-support]]) `[external]`.
- **A JVM é uma especificação:** HotSpot é a implementação padrão; OpenJ9 e GraalVM são outras `[skill: lang-managed]`.
- A JVM roda outras linguagens que compilam para bytecode: Kotlin, Scala, Groovy, Clojure.

## Na prática do curso

O Eclipse "aciona o JDK" ao rodar Run As → Java Application ([[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]). A instalação está no material `05-instalacao-jdk.md` ([[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]).

## Relações

- [[wiki/concepts/ambiente-de-execucao]]: a ideia geral de runtime.
- [[wiki/concepts/modelos-de-execucao]]: onde a JVM entra na abordagem híbrida.

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]
- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]
- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
- [[wiki/sources/curso-java-completo-cap-03-01-visao-geral-do-capitulo]]
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
