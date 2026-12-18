---
type: concept
title: "Classe Final ou Abstrata (herança projetada)"
aliases: ["final or abstract", "designed inheritance", "herança projetada", "classe base frágil", "fragile base class", "classe final", "sealed class"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [oop, heranca, java, kotlin, encapsulamento, decorator]
skill: tech-mentor-backend
status: draft
---

# Classe Final ou Abstrata (herança projetada)

Regra: uma classe ou proíbe a herança (`final`) ou foi feita para ela (`abstract`, com os pontos de extensão marcados). O perigo está no meio: a classe concreta que qualquer um pode estender sem que o autor tenha pensado nisso. É a sétima virtude de [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]].

## O risco: classe base frágil

Quando a filha sobrescreve `read()`, todo método do pai que chama `read()` passa a usar a versão nova. O pai não sabe, e a filha só descobre lendo o código dele. O inverso também quebra: uma mudança aparentemente segura no pai pode estragar as filhas. Esse é o problema da **classe base frágil** `[external]` ([Wikipedia](https://en.wikipedia.org/wiki/Fragile_base_class)). É o mesmo vazamento que Ousterhout atribui à herança de implementação ([[wiki/concepts/heranca-vs-composicao]]).

## As duas saídas

- **Final + [[wiki/concepts/decorator-pattern|decorador]].** A classe nova implementa a mesma interface, recebe a original no construtor e acrescenta o que precisa. Exige que exista interface.
- **Abstrata com pontos marcados.** Métodos concretos `final`, variações em métodos abstratos. É o [[wiki/concepts/template-method-pattern]].

Em 2017 o autor ficou só com a primeira: sem herança de implementação, toda classe deve ser final.

## Quem mais defende, e quem não

`[external]`

- **Josh Bloch** resume a ideia em *Effective Java*: projete e documente para herança, ou proíba. Citado por Fowler em [DesignedInheritance](https://martinfowler.com/bliki/DesignedInheritance.html).
- **Fowler discorda em parte.** No mesmo texto diz preferir a herança aberta e trocaria o "proíba" por "desencoraje": quem estende assume a consequência.
- **Kotlin** adotou a regra como padrão: classes são finais, e `open` libera a herança ([docs](https://kotlinlang.org/docs/inheritance.html)).
- **Java 17** trouxe um terceiro estado, que o post (2014) não podia prever: `sealed`, em que o autor lista quem pode estender ([JEP 409](https://openjdk.org/jeps/409)).

## Quando incomoda

`[inferência]` Em biblioteca pública, `final` tira do usuário a saída de emergência para contornar um bug. Em código da própria equipe o custo é baixo, porque remover o `final` é uma linha. Frameworks que geram subclasses em tempo de execução (proxies de ORM e de injeção) podem não aceitar classe final; confira antes de adotar a regra no projeto inteiro.

## Key Sources

- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — "final ou abstrata, nada no meio"; sobrescrita contra decoração
