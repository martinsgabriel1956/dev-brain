---
type: entity
title: "Java"
aliases: ["linguagem Java", "Java SE", "JDK"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 5
tags: [java, linguagem, jvm, bytecode, lang-managed]
skill: cs-fundamentals
status: stub
---

# Java

Linguagem de programação escolhida no [[wiki/entities/curso-java-completo-nelio-alves]]. Segue a abordagem híbrida de [[wiki/concepts/modelos-de-execucao]]: o `javac` compila `Main.java` para [[wiki/concepts/bytecode]] (`Main.class`), que a JVM ([[wiki/concepts/maquina-virtual]]) executa ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]).

## Primeiro programa (média de dois números)

```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double x, y, media;
        System.out.print("Digite o primeiro numero: ");
        x = sc.nextDouble();
        System.out.print("Digite o segundo numero: ");
        y = sc.nextDouble();
        media = (x + y) / 2.0;
        System.out.println("Media = " + media);
        sc.close();
    }
}
```

Fonte: [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]. Comparado a C, C++ e C#, é a mesma lógica com regras léxicas e sintáticas diferentes ([[wiki/concepts/linguagem-de-programacao]]).

## Na wiki

- Java/Kotlin → bytecode → JVM como exemplo de que a linguagem de alto nível não fala direto com a máquina: [[wiki/concepts/compilador]].
- Ferramenta do curso: [[wiki/entities/eclipse-ide]].
- [[wiki/concepts/javadoc-api-reference]] e [[wiki/concepts/javaspaces]] tratam de partes do ecossistema.

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: a linguagem do curso; precisa de máquina virtual
- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]: programa da média em Java
- [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]: Eclipse e NetBeans
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: `.java` → `.class` → JVM
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
