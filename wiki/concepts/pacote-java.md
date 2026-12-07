---
type: concept
title: "Pacote (package) em Java"
aliases: ["package", "pacote", "package Java", "pacote Java", "package by layer", "package by feature"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 3
tags: [java, pacote, package, organizacao-de-codigo, lang-managed]
skill: lang-managed
status: draft
---

# Pacote (package) em Java

"Agrupamento **lógico** de classes relacionadas" ([[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]). Na hierarquia do curso: classe → pacote → [[wiki/concepts/modulo-java-jpms|módulo]] → aplicação. Exemplo dos slides: pacotes `entities`, `services` e `repositories` ([[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]).

```java
package com.loja.entities;

public class Produto { ... }
```

## O que o pacote faz além de agrupar `[external]`

- **Namespace:** o nome completo da classe é `com.loja.entities.Produto`; duas classes `Produto` podem coexistir em pacotes diferentes. Convenção: domínio invertido, tudo minúsculo.
- **Pastas:** o pacote espelha o diretório (`src/com/loja/entities/Produto.java`).
- **Visibilidade:** sem modificador, membros são *package-private*, visíveis só dentro do pacote. É a unidade de encapsulamento abaixo do módulo.
- **`import`:** classes de outro pacote são usadas com `import`; `java.lang` é importado sempre.
- **Pacote padrão:** sem `package`, a classe fica no pacote sem nome, como no primeiro programa do curso ([[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]); serve para exemplos, não para projeto.

## Por camada ou por funcionalidade

O exemplo do curso agrupa por **papel técnico** (*package by layer*: entidades, serviços, [[wiki/concepts/repository-pattern|repositórios]]). A alternativa é agrupar por **funcionalidade** (*package by feature*: `pedido/`, `cliente/`), em que cada pacote contém sua entidade, serviço e repositório e expõe pouco. Ela favorece encapsulamento com *package-private* e é a base de um [[wiki/concepts/monolito-modular]] `[skill: lang-managed]`. Trade-off discutido em [[wiki/concepts/arquitetura-modular]].

## Key sources

- [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]
- [[wiki/sources/curso-java-completo-cap-03-06-primeiro-programa-java-no-eclipse]]
- [[wiki/sources/curso-java-completo-cap-03-slides-introducao-linguagem-java]]
