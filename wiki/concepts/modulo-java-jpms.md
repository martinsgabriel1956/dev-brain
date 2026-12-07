---
type: concept
title: "Módulo Java (JPMS, Project Jigsaw)"
aliases: ["JPMS", "Java Platform Module System", "Project Jigsaw", "module-info.java", "módulo Java", "módulos Java 9"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 5
tags: [java, modulo, jpms, jigsaw, java-9, encapsulamento, lang-managed]
skill: lang-managed
status: draft
---

# Módulo Java (JPMS, Project Jigsaw)

Desde o Java 9, um módulo é um "agrupamento lógico de pacotes relacionados" ([[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]); exemplos dos slides: um módulo `Financial` (entities, services, repositories) e um `Graphics` (Graphics3D, Graphics2D, Utilities). Veio do Project Jigsaw ([[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]]).

```java
// module-info.java
module com.loja.financeiro {
    requires java.sql;
    exports com.loja.financeiro.services;   // só este pacote fica visível fora
}
```

## O que o módulo resolve `[skill: lang-managed]` `[external]`

- **Encapsulamento forte:** com [[wiki/concepts/pacote-java|pacotes]], tudo que é `public` é visível para todo o classpath. Com módulos, pacote não exportado fica inacessível, mesmo com classes públicas.
- **Dependências explícitas:** `requires` declara de quais módulos este depende; falta de módulo dá erro na inicialização, não um `NoClassDefFoundError` no meio da execução.
- **JDK modular:** o próprio JDK foi quebrado em ~70 módulos (`java.base`, `java.sql`, `java.desktop`...), o que permitiu remover partes (o Java 11 tirou os módulos de Java EE e CORBA) e gerar runtimes enxutos com `jlink` ([[wiki/concepts/jdk-jre-jvm]]).

## Por que o curso desmarca

Nas aulas 06 e 07 o projeto é criado **sem módulo** ([[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]], [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]). Um projeto modular precisa declarar `requires` para cada módulo além de `java.base`, o que confunde iniciantes. Boa parte do ecossistema (Spring Boot inclusive) também roda no classpath, sem `module-info.java`; a adoção de JPMS em aplicações é baixa, ao contrário de bibliotecas e do próprio JDK `[skill: lang-managed]`.

## Lógico × físico

O curso diz que o *runtime* é o agrupamento físico. O módulo costuma ser distribuído como um JAR modular (JAR com `module-info.class`); o `jlink` junta módulos num runtime image instalável `[external]`.

## Relações

- [[wiki/concepts/arquitetura-modular]], [[wiki/concepts/monolito-modular]]: a mesma ideia em nível de arquitetura.
- [[wiki/concepts/tipos-de-modulos]]: módulos em outras linguagens.

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]
- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
- [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]
- [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]]
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
