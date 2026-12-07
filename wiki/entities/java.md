---
type: entity
title: "Java"
aliases: ["linguagem Java", "Java SE", "JDK"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 14
tags: [java, linguagem, jvm, bytecode, lang-managed, lts, jdk, java-25]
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

## Linguagem e plataforma (cap. 03)

- **Linguagem e plataforma:** regras sintáticas + API + ambientes de execução ([[wiki/concepts/jdk-jre-jvm]]).
- **História:** criado pela [[wiki/entities/sun-microsystems]] em meados dos anos 90 para resolver memória manual, portabilidade falha e dispositivos diversos; da [[wiki/entities/oracle]] desde 2010 ([[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]).
- **Edições:** SE, ME, EE (hoje Jakarta EE) ([[wiki/concepts/edicoes-do-java]]).
- **Versões:** uma a cada seis meses, LTS a cada dois anos (8, 11, 17, 21, 25) ([[wiki/concepts/lts-long-term-support]]; mapa por versão em [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]]).
- **Execução:** bytecode "platform agnostic" e [[wiki/concepts/compilacao-jit]] na JVM.
- **Estrutura:** classe → [[wiki/concepts/pacote-java]] → [[wiki/concepts/modulo-java-jpms]] → aplicação.
- **Ponto de entrada:** `public static void main(String[] args)` ou, desde o Java 25, `void main()` com `IO.println` ([[wiki/concepts/metodo-main-java]]).

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: a linguagem do curso; precisa de máquina virtual
- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]: programa da média em Java
- [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]: Eclipse e NetBeans
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: `.java` → `.class` → JVM
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
- [[wiki/sources/curso-java-completo-cap-03-01-visao-geral-do-capitulo]]
- [[wiki/sources/curso-java-completo-cap-03-02-entendendo-as-versoes-do-java]]: LTS × intermediárias
- [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]]: recursos por versão
- [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]: histórico e edições
- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]: JVM e JIT
- [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]: classe, pacote, módulo
- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]: Olá mundo clássico
- [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]: `void main()`
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
