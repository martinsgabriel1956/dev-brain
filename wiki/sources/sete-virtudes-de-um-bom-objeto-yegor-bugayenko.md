---
type: source
title: "Sete Virtudes de um Bom Objeto (Yegor Bugayenko, 2014)"
aliases: ["seven virtues of a good object", "sete virtudes de um bom objeto", "virtudes do objeto"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 0
tags: [oop, elegant-objects, imutabilidade, interface, decorator, heranca, naming, static, java, yegor-bugayenko, lang-managed]
skill: tech-mentor-backend
status: stable
source_file: /home/nemomartins/Documentos/new/dev-study/raw/sete-virtudes-de-um-bom-objeto-yegor-bugayenko.md
source_url: "https://www.yegor256.com/2014/11/20/seven-virtues-of-good-object.html"
author: "Yegor Bugayenko"
date_published: "2014-11-20"
date_ingested: 2026-12-17
---

## TL;DR

Post de opinião de [[wiki/entities/yegor-bugayenko]] (20/11/2014, atualizado em abril de 2017) que resume a escola dele de OOP, reunida aqui em [[wiki/concepts/objetos-elegantes]]. Um bom objeto: (1) representa algo que existe fora do programa, (2) só tem métodos públicos previstos em interface, (3) encapsula algo que o distingue, (4) é imutável, (5) vem de classe sem nada estático, (6) tem nome do que é, não do que faz, (7) vem de classe final ou abstrata. As virtudes 4 e 7 têm apoio forte fora do autor. As 1, 2 e 6 são regras de estilo rígidas, e parte dos argumentos técnicos das virtudes 2, 3 e 5 não se sustenta (ver a tabela de conferência).

O raw não é tradução integral: a licença do blog proíbe copiar ou modificar os `.md` dos posts, então `raw/` guarda uma versão reescrita, com exemplos próprios.

## Key Claims

- **Classe não é organizador de funções, objeto não é estrutura de dados.** Abre contra uma frase de [[wiki/entities/martin-fowler]] sobre bibliotecas. A classe é quem constrói os objetos, não um molde passivo. [opinião; ver [[wiki/concepts/objeto-vs-estrutura-de-dados]]]
- **1. Existe na vida real.** O objeto representa uma entidade fora do escopo do programa (arquivo, requisição HTTP, linha). Controller, parser, validador, service locator, [[wiki/concepts/singleton-pattern|singleton]] e [[wiki/concepts/factory-pattern|factory]] não representam nada. A maioria dos [[wiki/concepts/design-patterns|padrões GoF]] seria antipadrão. [opinião]
- **2. Trabalha por contrato.** Todo método público implementa um método de interface; sem isso não haveria mock nem decoração. [misto: a decoração precisa mesmo da interface; o mock não]
- **3. É único.** Objeto que não encapsula nada tem clones idênticos. [[wiki/concepts/classe-utilitaria|Classe utilitária]] nem produz objetos. [média: o princípio é defensável, o exemplo não mostra o que diz]
- **4. É imutável.** O estado encapsulado não muda, mas os métodos podem devolver valores diferentes: um objeto que guarda uma URL e a consulta é imutável. Sem setters. [alta para os benefícios gerais de [[wiki/concepts/imutabilidade]]]
- **5. Nada estático.** Objeto é variável local, isolada e descartável; classe com estáticos é sempre global. Por isso a programação "orientada a classes" não decompõe. [média: vale para estado e I/O estáticos, não para função pura]
- **6. Nome não é cargo.** Diz o que a coisa é (`DataFile`), não o que faz (`FileReader`). Evitar "-er". Teste: dá para desenhar? [opinião; ver [[wiki/concepts/naming]]]
- **7. Final ou abstrata.** Sobrescrever um método muda o comportamento de todos os métodos do pai que o chamam. Classe final só se estende por [[wiki/concepts/decorator-pattern|decoração]]; classe abstrata marca onde aceita código. Em 2017 ele endurece: sem herança de implementação, toda classe deve ser final. [alta para o risco; ver [[wiki/concepts/classe-final-ou-abstrata]]]

## Conferência

| Afirmação do post | O que se verifica |
|---|---|
| Duas instâncias de `HTTPStatus` sem parâmetro são iguais: `assert first.equals(second)` | **Falso em Java.** A classe não sobrescreve `equals`, e o de `Object` compara referência `[external]` ([Javadoc](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html)). Testado no OpenJDK 25: dá `false`. São intercambiáveis, não iguais |
| Métodos estáticos não são thread-safe "por definição", porque sempre usam variáveis estáticas | **Falso como regra.** O próprio exemplo, `size(String file)`, não usa nenhuma. Só há corrida com estado mutável compartilhado |
| Não se pode fazer mock de método estático, a não ser com PowerMock | **Desatualizado.** O Mockito faz desde a 3.4.0 `[external]` ([fonte](https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java)). A crítica de design continua: a chamada direta não tem ponto de troca |
| Objeto sem interface não pode ter mock | **Falso.** O Mockito faz mock de classe concreta, e desde a 5.0.0 até de classe final por padrão `[external]` (mesma fonte) |
| Objeto imutável é sempre thread-safe | **Vale com `final`.** A garantia do modelo de memória é para campos `final` `[external]` ([JLS 17.5](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html)). O exemplo anotado com `@Immutable` deixa o campo `page` sem `final` |
| Exemplo da classe abstrata `ValidatedHTTPStatus` | **Não compila.** Usa `this.origin`, que não foi declarado (testado). E `isValid()` não recebe o código que deveria validar |

Nada disso derruba as virtudes 4 e 7. Enfraquece os argumentos técnicos das virtudes 2, 3 e 5.

## Entidades Mencionadas

- [[wiki/entities/yegor-bugayenko]] — autor
- [[wiki/entities/martin-fowler]] — citado na abertura como exemplo do engano

## Conceitos Relacionados

- [[wiki/concepts/objetos-elegantes]] — página nova; a escola e as sete virtudes
- [[wiki/concepts/classe-final-ou-abstrata]] — página nova; a virtude 7 e a classe base frágil
- [[wiki/concepts/imutabilidade]], [[wiki/concepts/temporal-coupling]] — virtude 4
- [[wiki/concepts/classe-utilitaria]], [[wiki/concepts/metodo-estatico-e-testabilidade]] — virtude 5
- [[wiki/concepts/naming]] — virtude 6
- [[wiki/concepts/decorator-pattern]], [[wiki/concepts/heranca-vs-composicao]], [[wiki/concepts/template-method-pattern]] — virtude 7
- [[wiki/concepts/objeto-vs-estrutura-de-dados]], [[wiki/concepts/getters-e-setters]], [[wiki/concepts/programacao-orientada-a-objetos]]
- [[wiki/concepts/singleton-pattern]], [[wiki/concepts/factory-pattern]], [[wiki/concepts/design-patterns]] — o que fica de fora pela virtude 1
- [[wiki/concepts/over-engineering]], [[wiki/concepts/classite]] — o custo que o post não discute

## Contradições e Tensões com a Wiki

1. **Uma interface por classe.** A virtude 2 leva a interfaces com uma única implementação, que [[wiki/concepts/over-engineering]] lista como sinal de excesso. Sem outra implementação à vista, vale extrair a interface quando ela for necessária ([[wiki/concepts/extract-interface]]).
2. **Objetos sem nada real.** "Modelar o mundo real" é uma das definições de OO que Martin descarta por vaga ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]). Para Yegor, é a primeira virtude.
3. **Muitas classes pequenas.** Decorar cada variação produz o que Ousterhout chama de [[wiki/concepts/classite]]. É a mesma tensão do post sobre [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko|mixins]].
4. **GoF como antipadrão.** A virtude 7 depende do Decorator e mostra um [[wiki/concepts/template-method-pattern|Template Method]], os dois do GoF. Em 2016 o autor chamou o Decorator de favorito e o Template Method de errado, por usar herança de implementação `[external]` ([post](https://www.yegor256.com/2016/02/03/design-patterns-and-anti-patterns.html)). Na prática, retira a metade "abstrata" da virtude 7.
5. **Imutável × entidade com ciclo de vida.** [[wiki/concepts/encapsulamento]] protege o estado com métodos de comando (`decreaseStock`) que alteram o objeto. Para Yegor, o objeto não deveria mudar nunca. A skill fica no meio: Value Object é imutável, e a raiz do agregado protege invariantes [skill: tech-mentor-backend].

## Quotes Brutas Preservadas

> "Classes are not organizers of functions."

## Open Questions

- Como modelar com objetos imutáveis uma entidade que muda de estado, como um pedido? O post só mostra objetos que apontam para algo externo.
- A virtude 3 e a 1 entram em conflito com serviços sem estado, comuns em Spring e NestJS? Pelo critério do autor, sim; ele não trata do caso.

## Notas da versão em raw

Raw reescrito, não traduzido (LICENSE.txt de github.com/yegor256/blog, relida nesta data, exclui os `.md`). Exemplos próprios (`Sensor`, `Temperatura`, `Artigo`, `TemperaturaValidada`), compilados e executados no OpenJDK 25. Corrigem em silêncio dois defeitos do original: campos `final` e a classe abstrata que compila e recebe o valor a validar. Os nomes citados nesta página (`HTTPStatus`, `DataFile`, `ValidatedHTTPStatus`) são os do original.
