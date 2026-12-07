---
type: source
title: "Estrutura de uma aplicação Java (Curso Java COMPLETO, cap. 03, aula 05)"
aliases: ["Nelio Alves cap 03 aula 05", "classe pacote módulo aplicação Java"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, classe, pacote, modulo, jpms, runtime, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Estrutura de uma aplicação Java (Curso Java COMPLETO, cap. 03, aula 05)

## TL;DR

Hierarquia de agrupamento de uma aplicação [[wiki/entities/java]], de dentro para fora: **classe** (unidade lógica básica; todo código fica em classes) → **[[wiki/concepts/pacote-java|pacote]]** (agrupamento lógico de classes relacionadas: `entities`, `services`, `repositories`) → **[[wiki/concepts/modulo-java-jpms|módulo]]** (Java 9+, agrupamento lógico de pacotes: um módulo `Financial`, outro `Graphics`) → **aplicação** (agrupamento de módulos, como um sistema de comércio eletrônico). Esses agrupamentos são lógicos, de código; o *build* ou *runtime* é o agrupamento físico, em arquivos que se instalam.

## Key Claims

- "A unidade lógica básica de um programa orientado a objetos é a classe"; "todo código em Java tem que estar dentro de classes" ([[wiki/concepts/programacao-orientada-a-objetos]]).
- Pacote: agrupamento lógico de classes relacionadas; exemplos por papel: entidades (Produto, Cliente, Pedido), serviços (e-mail, pedidos, login), repositórios (acesso a dados) ([[wiki/concepts/repository-pattern]]).
- Módulo: introduzido no Java 9, agrupamento lógico de pacotes relacionados.
- Lógico = nível conceitual, de código; físico = build/runtime, representado por arquivos, unidade instalável.
- Aplicação: agrupamento de módulos relacionados.

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/java]]

## Concepts

- [[wiki/concepts/pacote-java]], [[wiki/concepts/modulo-java-jpms]], [[wiki/concepts/programacao-orientada-a-objetos]], [[wiki/concepts/repository-pattern]], [[wiki/concepts/arquitetura-modular]]

## Precisões e tensões com a wiki

- **"Todo código tem que estar dentro de classes":** desde o Java 25, um arquivo-fonte compacto (`void main() { ... }`) não declara classe; o compilador cria uma classe implícita. A regra continua valendo por baixo, e a aula 07 do mesmo capítulo usa esse recurso ([[wiki/concepts/metodo-main-java]]) `[external]` (https://openjdk.org/jeps/512).
- **Pacote não é só agrupamento lógico:** também define namespace (`com.loja.entities.Produto`), visibilidade *package-private* e espelha a estrutura de pastas `[external]`.
- **Pacote por camada × por funcionalidade:** o exemplo `entities/services/repositories` é *package by layer*. A alternativa *package by feature* (`pedido/`, `cliente/`) é a base de monólitos modulares ([[wiki/concepts/monolito-modular]]); a wiki já discute o trade-off em [[wiki/concepts/arquitetura-modular]].
- **Módulo (JPMS):** é declarado em `module-info.java` com `requires` e `exports`; o ganho real é encapsulamento forte (pacote não exportado fica invisível) e `jlink` para gerar runtimes enxutos. No curso, o módulo fica desmarcado ao criar o projeto no Eclipse (aulas 06 e 07) `[skill: lang-managed]`.
- **"Build ou runtime":** a fala junta os dois. O artefato físico comum é o JAR (classes + recursos); um *runtime image* customizado sai do `jlink` `[external]`. O slide diz só "Runtime = Agrupamento físico".

## Continuação

- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
