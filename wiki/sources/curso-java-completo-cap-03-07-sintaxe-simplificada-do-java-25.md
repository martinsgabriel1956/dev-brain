---
type: source
title: "Sintaxe simplificada do Java 25 (Curso Java COMPLETO, cap. 03, aula 07)"
aliases: ["Nelio Alves cap 03 aula 07", "void main Java 25", "IO.println"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, java-25, main, compact-source-files, jep-512, io-println, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-07-sintaxe-simplificada-do-java-25.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Sintaxe simplificada do Java 25 (Curso Java COMPLETO, cap. 03, aula 07)

## TL;DR

Do Java 25 em diante, o programa principal pode ser só `void main() { IO.println("Olá mundo"); }`: sem `public class`, sem `public static`, sem `String[] args` e com `IO.println` no lugar de `System.out.println`. [[wiki/entities/nelio-alves]] cria um `segundo_projeto` no [[wiki/entities/eclipse-ide]] (módulo desmarcado, sem pacote), apaga a assinatura clássica e roda como Java Application. É o recurso da JEP 512, detalhado em [[wiki/concepts/metodo-main-java]].

## Key Claims

- A partir da versão 25, o programa principal aceita a forma enxuta `void main()`.
- O comando de escrita também foi simplificado: `IO.println`.
- Roda igual pelo Eclipse (Run As → Java Application).
- O nome da classe principal fica a gosto: `Program` ou `Main`.

## O programa

```java
void main() {
    IO.println("Olá mundo");
}
```

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/eclipse-ide]], [[wiki/entities/java]]

## Concepts

- [[wiki/concepts/metodo-main-java]], [[wiki/concepts/lts-long-term-support]]

## Precisões `[external]` (https://openjdk.org/jeps/512)

Verificado na página da JEP 512 (status *Closed / Delivered*, release 25). Confiança alta.

- **Três mudanças distintas** que a aula mostra juntas: (1) **método `main` de instância**, sem `static`, `public` e parâmetro; (2) **arquivo-fonte compacto**, sem declaração de classe (o compilador cria uma classe implícita, final, no pacote sem nome); (3) a classe nova **`java.lang.IO`**, com `print`, `println` e `readln`.
- **Aula × Eclipse:** a aula cria uma classe pelo assistente New Class e depois "apaga isso tudo"; o arquivo fica sem `class`, ou seja, é um arquivo compacto. Dentro de uma classe normal também vale `void main()`, mas aí `IO` precisa estar disponível (está, em `java.lang`).
- **Imports automáticos:** num arquivo compacto, todas as classes públicas de pacotes exportados por `java.base` (`java.util.List`, `java.io`, ...) ficam importadas sem `import` (via JEP 511, *module import declarations*).
- **Histórico:** prévia como "Unnamed Classes and Instance Main Methods" no 21 (JEP 445), segunda prévia no 22 (JEP 463), terceira no 23 (JEP 477), quarta no 24 (JEP 495), final no 25. Daí o 25 ser a primeira LTS em que dá para usar sem `--enable-preview`.
- **Para que serve:** "on-ramp" para iniciantes e scripts; o código cresce para a forma completa sem jogar fora o aprendido. Programas maiores continuam com classes, pacotes e `public static void main(String[] args)`, que segue válido.

## Continuação

- Slides do capítulo: [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
- Aula anterior (forma clássica): [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
