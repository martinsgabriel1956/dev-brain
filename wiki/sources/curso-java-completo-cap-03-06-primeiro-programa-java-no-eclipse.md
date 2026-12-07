---
type: source
title: "Primeiro programa Java no Eclipse (Curso Java COMPLETO, cap. 03, aula 06)"
aliases: ["Nelio Alves cap 03 aula 06", "Olá mundo Java Eclipse"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, eclipse, hello-world, main, system-out-println, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Primeiro programa Java no Eclipse (Curso Java COMPLETO, cap. 03, aula 06)

## TL;DR

Passo a passo no [[wiki/entities/eclipse-ide]]: File → New → Java Project com nome simples (`primeiro_projeto`, sem espaço nem acento), **módulo desmarcado**; botão direito em `src` → New → Class, sem pacote, nome `Program`; dentro, a assinatura clássica `public static void main(String[] args)` e `System.out.println("Olá mundo!");`. Run As → Java Application compila com o JDK e mostra o resultado na aba Console. Sem explicar ainda cada palavra da assinatura ([[wiki/concepts/metodo-main-java]]).

## Key Claims

- Nome de projeto sem espaço e sem acento, "para evitar algum imprevisto de incompatibilidade".
- Desmarcar a criação de módulo: o curso não usa [[wiki/concepts/modulo-java-jpms|módulos]] neste momento.
- O Eclipse cria a pasta do projeto no workspace e uma subpasta `.metadata`, configuração interna em que não se mexe.
- Classe criada sem [[wiki/concepts/pacote-java|pacote]] por enquanto; pacotes vêm depois.
- `public static void main(String[] args)`: "vamos, por enquanto, aceitar que essa é a sintaxe básica".
- `System.out.println` imprime a mensagem entre aspas; Run As → Java Application aciona o JDK, compila e roda.
- `Ctrl` + `+` aumenta a fonte no editor.

## O programa

```java
public class Program {
    public static void main(String[] args) {
        System.out.println("Olá mundo!");
    }
}
```

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/eclipse-ide]], [[wiki/entities/java]]

## Concepts

- [[wiki/concepts/metodo-main-java]], [[wiki/concepts/jdk-jre-jvm]], [[wiki/concepts/pacote-java]], [[wiki/concepts/modulo-java-jpms]], [[wiki/concepts/ide]]

## Precisões

- **Por que desmarcar o módulo:** com `module-info.java`, o projeto vira módulo nomeado e precisa declarar `requires` para usar módulos além de `java.base` (ex.: `java.sql`); para iniciante isso só atrapalha `[skill: lang-managed]`.
- **Classe no pacote padrão** (sem `package`) funciona para exemplos, mas não pode ser importada por classes de pacotes nomeados e é desaconselhada em projeto real `[external]`.
- **"Acionou meu JDK, compilou":** o Eclipse usa o próprio compilador incremental (ECJ), não o `javac`, e grava os `.class` em `bin/`; a JVM do JDK configurado é que executa `[external]`. Confiança alta.
- **Fora da IDE:** o mesmo arquivo roda com `java Program.java` desde o Java 11 (JEP 330), sem `javac` explícito `[external]`.

## Continuação

- [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]
