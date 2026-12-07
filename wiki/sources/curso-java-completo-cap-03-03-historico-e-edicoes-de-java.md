---
type: source
title: "Histórico e edições de Java (Curso Java COMPLETO, cap. 03, aula 03)"
aliases: ["Nelio Alves cap 03 aula 03", "Java ME SE EE", "contextualização do Java"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [java, historia, java-se, java-ee, java-me, jakarta-ee, sun-microsystems, oracle, curso, lang-managed]
skill: lang-managed
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-03-03-historico-e-edicoes-de-java.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Histórico e edições de Java (Curso Java COMPLETO, cap. 03, aula 03)

## TL;DR

[[wiki/entities/java]] é ao mesmo tempo **linguagem** (regras sintáticas) e **plataforma** (API e [[wiki/concepts/ambiente-de-execucao|ambientes de execução]]): quem roda instala o ambiente de execução; quem desenvolve instala o kit de desenvolvimento ([[wiki/concepts/jdk-jre-jvm]]). Nasceu para resolver três dores do fim dos anos 80 e início dos 90: [[wiki/concepts/gerenciamento-de-memoria]] manual com ponteiros (C, C++), portabilidade falha entre sistemas operacionais e uso em dispositivos diversos. Criado pela [[wiki/entities/sun-microsystems]] em meados dos anos 90, comprado pela [[wiki/entities/oracle]] em 2010. Três [[wiki/concepts/edicoes-do-java|edições]]: ME (embarcados, IoT), SE (o core, que se aprende primeiro) e EE (especificações corporativas como Servlet e JPA).

## Key Claims

- Controle manual de memória fazia C e C++ "de um nível mais baixo" e os softwares "mais suscetíveis a terem erros" ([[wiki/concepts/alto-nivel-vs-baixo-nivel]]).
- Portabilidade falha: mesmo com padrão e compiladores para várias plataformas, C exigia reescrever partes ao trocar de SO ([[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]]).
- Java foi revolução no mercado corporativo por ser "totalmente orientada a objetos" e de mais alto nível ([[wiki/concepts/programacao-orientada-a-objetos]]).
- Código compilado para [[wiki/concepts/bytecode]] e executado em [[wiki/concepts/maquina-virtual]]; plataforma "portável, segura e robusta".
- Domina o mercado corporativo "desde o fim do século 20"; "de acordo com alguns índices", a linguagem mais usada do mundo.
- Foi o padrão Android por muitos anos; hoje também se usa Kotlin.
- Java SE "é o core do Java", para desktop e servidores e, conforme a ferramenta, web.
- Java EE: conjunto de especificações para Java corporativo; Servlet (requisições de servidor) e JPA (persistência com mapeamento objeto-relacional, usado no curso).

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/java]], [[wiki/entities/sun-microsystems]], [[wiki/entities/oracle]]

## Concepts

- [[wiki/concepts/edicoes-do-java]], [[wiki/concepts/jdk-jre-jvm]], [[wiki/concepts/gerenciamento-de-memoria]], [[wiki/concepts/alto-nivel-vs-baixo-nivel]], [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]], [[wiki/concepts/programacao-orientada-a-objetos]], [[wiki/concepts/bytecode]], [[wiki/concepts/maquina-virtual]], [[wiki/concepts/ambiente-de-execucao]]

## Precisões e tensões com a wiki

- **"Totalmente orientada a objetos":** Java tem tipos primitivos (`int`, `double`, `boolean`) que não são objetos e métodos `static` que não pertencem a instância; por isso costuma ser chamada de "predominantemente" OO `[external]`. Desde o Java 8 também tem traços funcionais (lambdas).
- **"A linguagem mais utilizada do mundo":** desatualizado. Python lidera TIOBE, PYPL e a pesquisa do Stack Overflow há alguns anos; Java fica entre os cinco primeiros `[external]` (https://www.tiobe.com/tiobe-index/). Confiança alta na liderança do Python; a posição exata do Java varia por índice.
- **Java EE hoje é Jakarta EE:** a Oracle passou o Java EE para a Eclipse Foundation em 2017; o nome virou Jakarta EE e, a partir da versão 9 (2020), os pacotes mudaram de `javax.*` para `jakarta.*` `[skill: lang-managed]`. Os links `oracle.com/technetwork/java/javaee` dos slides são legado ([[wiki/concepts/edicoes-do-java]]).
- **Android:** "a maioria dos sistemas Android que você tem hoje ainda são em Java" é discutível; o Google declarou o Android "Kotlin-first" em 2019 e a maior parte dos apps novos é em Kotlin `[external]`. Confiança média sobre proporções atuais.
- **Datas:** o Java 1.0 saiu em janeiro de 1996 (anunciado em maio de 1995); a compra da Sun pela Oracle concluiu em janeiro de 2010 `[external]`.
- A "segurança" do Java vem em boa parte da ausência de aritmética de ponteiros e do coletor de lixo, ligando aos problemas do histórico ([[wiki/concepts/aritmetica-de-ponteiros]]).

## Continuação

- [[wiki/sources/curso-java-completo-cap-03-04-jdk-jvm-maquina-virtual-do-java]]
