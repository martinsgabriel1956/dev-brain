---
type: concept
title: "Método main em Java (clássico e simplificado do Java 25)"
aliases: ["main", "public static void main", "void main", "instance main methods", "compact source files", "arquivo-fonte compacto", "JEP 512", "IO.println", "Hello World Java"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 3
tags: [java, main, jep-512, java-25, compact-source-files, io-println, lang-managed]
skill: lang-managed
status: draft
---

# Método main em Java (clássico e simplificado do Java 25)

Ponto de entrada de um programa [[wiki/entities/java]]: a JVM procura o método `main` da classe que mandaram executar.

## Forma clássica

```java
public class Program {
    public static void main(String[] args) {
        System.out.println("Olá mundo!");
    }
}
```

O curso pede para "aceitar por enquanto" a assinatura ([[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]). O que cada parte significa `[external]`:

- `public`: a JVM, de fora da classe, precisa enxergar o método.
- `static`: chamado sem criar um objeto da classe.
- `void`: não devolve valor (o código de saída vem de `System.exit`).
- `String[] args`: argumentos da linha de comando (`java Program a b` → `args = {"a", "b"}`).
- `System.out.println`: `System` é uma classe de `java.lang`, `out` é um campo estático do tipo `PrintStream`, `println` imprime e quebra linha.

## Forma do Java 25 (JEP 512)

```java
void main() {
    IO.println("Olá mundo");
}
```

Mostrada em [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]. São três recursos, finalizados no Java 25 `[external]` (https://openjdk.org/jeps/512):

1. **`main` de instância:** pode omitir `public`, `static` e o parâmetro. A JVM cria a instância e chama o método.
2. **Arquivo-fonte compacto:** métodos e campos soltos no arquivo, sem `class`. O compilador cria uma classe implícita final, no pacote sem nome; ela não pode ser referenciada por nome por outras classes.
3. **`java.lang.IO`:** métodos estáticos `print`, `println` e `readln`, este último para ler do console sem `Scanner` nem `BufferedReader`.

Num arquivo compacto, as classes públicas dos pacotes exportados por `java.base` ficam importadas automaticamente (`List`, `Map`, `Files`...), via JEP 511.

## Por que existe

A JEP chama de *on-ramp*: o iniciante escreve um programa sem precisar de classe, `static` e arrays antes da hora, e depois cresce o código para a forma completa sem descartar o que aprendeu. Passou por quatro prévias (JEPs 445, 463, 477, 495, do 21 ao 24) antes de ficar final numa LTS ([[wiki/concepts/lts-long-term-support]]).

## Limites

- Arquivo compacto é para programa pequeno e script; não tem pacote, então não entra num projeto organizado em [[wiki/concepts/pacote-java|pacotes]].
- A forma clássica continua válida e é a que aparece em praticamente todo código existente e em frameworks.
- Precisa de JDK 25+; em versões anteriores, só com `--enable-preview` a partir do 21.

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
- [[wiki/sources/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25]]
- [[wiki/sources/curso-java-completo-cap-03-material-04-versoes-do-java]]
