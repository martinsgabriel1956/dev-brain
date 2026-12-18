---
type: concept
title: "Decorator Pattern"
aliases: ["padrão decorator", "design pattern decorator"]
date_created: 2026-05-01
date_updated: 2026-12-17
source_count: 11
tags: [design-patterns, structural, decorator, oop]
skill: tech-mentor-backend
status: stub
---

## Definição

Padrão estrutural que adiciona comportamento a objetos em cadeia (wrapping recursivo), sem alterar a classe original. Foco em extensão funcional.

## Definição formal (GOF, via xUnitPatterns.com)

[[wiki/sources/decorator-xunitpatterns]] cita a formulação canônica do [[wiki/entities/gang-of-four|GOF]] (*Design Patterns*, 1994), que as fontes em vídeo abaixo parafraseiam sem citar diretamente:

> "Attach additional responsibilities to an object dynamically. Decorators provide a flexible alternative to subclassing for extending functionality."
> — GOF, citado por Gerard Meszaros

Resumo do próprio Meszaros: um Decorator é "um objeto posicionado entre um cliente e outro objeto com o propósito de adicionar comportamento" — que **implementa a mesma interface** do objeto decorado e adiciona comportamento antes ou depois de delegar a mesma chamada que recebeu. Essa é a mesma mecânica de "recebe o objeto decorado externamente + chama o método correspondente antes/depois de decorar" já descrita abaixo com os exemplos de notificações e `ImageProcessor` — agora com a fonte primária original por trás da definição informal.

## Diferença do Proxy

| | Decorator | Proxy |
|---|---|---|
| Motivação | Extensão de comportamento em cadeia | Controle de acesso / interceptação |
| Instanciação | Recebe o objeto decorado externamente | Geralmente cria/recebe o objeto real internamente |
| Quantidade de wrappers | Múltiplos encadeados | Normalmente um único interceptador |

Ambos encapsulam um objeto e implementam a mesma interface — a diferença está na **intenção**.

## Exemplo: encadeamento de canais de notificação

[[wiki/sources/seis-design-patterns-mais-usados-na-pratica]] ilustra o Decorator com um sistema de notificações que começa só com e-mail e depois precisa mandar por Slack e SMS também. Em vez de uma classe "Deus" que faz tudo, cada canal vira um decorator — `SlackDecorator` recebe um `notifier` no constructor, chama o `send` do objeto original e adiciona a lógica do Slack por cima. Encadeando os decorators, cada camada adiciona comportamento sem alterar as anteriores, e a combinação é escolhida montando a cadeia (quer só e-mail e SMS, sem Slack? não adiciona o `SlackDecorator`).

## Exemplo: pipeline de processamento de imagem

[[wiki/sources/design-pattern-decorator-renato-augusto]] ilustra o padrão com um módulo `ImageProcessor` de upload/edição de imagens. Um `BasicImageProcessor` faz o processamento básico (validar metadados/extensão, salvar em `uploads/`); quando surgem novas demandas — marca d'água e redimensionamento —, cada uma vira um decorator (`WatermarkImageProcessor`, `ResizeImageProcessor`) que recebe um `ImageProcessorInterface` no construtor, chama o `process` do objeto envolvido, pega o caminho retornado e aplica seu comportamento por cima, gerando um novo arquivo. O código cliente monta a cadeia sobrescrevendo a variável (`resize(watermark(basic))`).

Essa fonte traz dois ângulos que reforçam a definição:

- **Justificativa via [[wiki/concepts/open-closed-principle]]:** a motivação explícita é não modificar uma classe já em produção (risco de bugs), estendendo por wrapping. Classes "abertas para extensão, fechadas para modificação".
- **Contraste com Chain of Responsibility:** a execução é em cadeia (`Resize.process` → `Watermark.process` → `Basic.process`), semelhante a Chain of Responsibility / Middleware — mas no Decorator a **ordem dos wrappers não é obrigatória** e nem todos precisam ser aplicados; o que manda é a instância atual e o método comum da interface compartilhada.

**Nota de precisão:** a fonte equipara os *decorators de linguagem* do TypeScript (`@Injectable` do Angular, `@Component` do NestJS) ao Decorator Pattern estrutural do GoF. A analogia funcional procede — ambos adicionam comportamento sem alterar a classe original —, mas a mecânica é diferente: decorators de linguagem operam via metadata/reflection em tempo de definição da classe, enquanto o Decorator GoF é wrapping de objeto em runtime, implementando a mesma interface do objeto decorado.

## `java.io`: Ótimo Exemplo de Decorator, Péssimo Exemplo de API

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] destaca a API de I/O do Java (`FileInputStream` → `BufferedInputStream` → `ObjectInputStream`) como o exemplo mais citado do padrão Decorator em livros e cursos — e, simultaneamente, um dos exemplos mais citados de má API na comunidade Java, referenciado até hoje pelo comitê executivo da linguagem como erro reconhecido de design. As duas coisas não são contraditórias: o padrão em si está corretamente aplicado (cada classe adiciona comportamento por wrapping, implementando a mesma interface), mas o problema é a ausência de um caminho simples de alto nível para o caso comum (ler um arquivo inteiro) — só resolvido no Java 9. Ver [[wiki/concepts/modulo-profundo]] e [[wiki/concepts/red-flags-de-design]] (red flag Shallow Module) para o detalhamento do motivo estrutural.

## O mesmo `java.io` no texto do cap. 4

[[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] (4.7) traz o caso em primeira mão. Ousterhout não fala em Decorator: trata a cadeia `FileInputStream` → `BufferedInputStream` → `ObjectInputStream` como exemplo de [[wiki/concepts/classite]]. A crítica central é o buffer ser opcional: quem esquece de criar o `BufferedInputStream` fica com I/O lento. A composição em si pode continuar, desde que o caso comum (com buffer) seja o padrão e o jeito de desligá-lo fique separado na interface. Isso dá um limite prático ao padrão: empilhar decoradores é bom para variações, ruim quando quase todo mundo precisa da mesma pilha.

## O custo do Decorator (Ousterhout, cap. 7)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] (7.3) nomeia o padrão, o que o cap. 4 não fazia. O decorator encoraja duplicar a API entre camadas e tende a ser raso: muito *boilerplate* e muitos [[wiki/concepts/metodo-de-repasse|métodos de repasse]] para pouca função nova. Usado para cada recurso pequeno, gera [[wiki/concepts/classite]]. Antes de criar um, o livro pede quatro checagens: pôr a função na própria classe (o buffer é parte natural de I/O, e `InputStream` e `BufferedInputStream` "deveriam ter sido combinadas"), juntá-la ao caso de uso, juntá-la a um decorator existente ou fazer uma classe independente que não embrulhe a base (barras de rolagem fora da `Window`). O wrapper só se justifica, raramente, para traduzir uma interface externa imutável ([[wiki/concepts/adapter-pattern]]).

Tensão com a skill: a referência `design-patterns.md` descreve o Decorator como "alternativa a herança" para adicionar comportamento sem alterar a classe, sem custo [skill: tech-mentor-backend]. Ousterhout aceita o objetivo (separar extensão específica do núcleo geral) e contesta o meio quando a extensão é usada por quase todos.

## Decoradores componíveis contra mixins (Yegor Bugayenko)

[[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] usa o Decorator como alternativa a [[wiki/concepts/mixin-oop|mixins]]: `new AllCapsText(new TrimmedText(new PrintableText(new TextInFile(...))))` empilha comportamento como `include` empilha módulos, mas cada camada só conhece a interface da que embrulha, não o interior dela. Para [[wiki/entities/yegor-bugayenko]], isso deixa os objetos pequenos e coesos, enquanto o mixin incha a classe.

Tensão com a seção acima: são quatro camadas para ler e formatar um texto, exatamente o empilhamento que Ousterhout chama de raso e de [[wiki/concepts/classite]]. O post não discute o custo. Os dois concordam que a extensão deve ficar fora do núcleo; divergem sobre se cada pequena variação merece uma classe.

## O jeito de estender uma classe final (Yegor, 2014)

Em [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]], o Decorator é a contrapartida de proibir a herança: se a classe é `final`, estende-se embrulhando a instância. O exemplo é `OnlyValidStatus`, que recebe um `Status`, chama `read()` e lança exceção acima de 400. Ao contrário da sobrescrita, os métodos internos do objeto original continuam chamando a versão deles. O pré-requisito é a classe implementar uma interface. Ver [[wiki/concepts/classe-final-ou-abstrata]].

## Key Sources

- [[wiki/sources/decorator-xunitpatterns]]
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — `java.io` como exemplo simultâneo de bom Decorator didático e péssima API de uso — verbete de "External Patterns" do xUnitPatterns.com (Meszaros): cita a definição formal original do GOF, fonte primária em inglês para a definição já registrada nesta página
- [[wiki/sources/design-pattern-proxy]]
- [[wiki/sources/design-pattern-strategy]] — distinção Decorator (pele) vs Strategy (miolo/algoritmo)
- [[wiki/sources/seis-design-patterns-mais-usados-na-pratica]] — analogia dos filtros de foto do Instagram; exemplo de encadeamento de canais de notificação (e-mail → Slack → SMS); nota sobre decorators do TypeScript/Angular/NestJS
- [[wiki/sources/design-pattern-decorator-renato-augusto]] — pipeline `ImageProcessor` (básico → marca d'água → resize); composição recursiva, vínculo com Open/Closed e contraste com Chain of Responsibility
- [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] — citação breve como pattern-exemplo de OCP (adicionar funcionalidade à instância de um objeto sem alterar a classe original), sem exemplo de código nesta fonte
- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] — `java.io` como classite e a regra de tornar o caso comum simples (4.7)
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — 7.3: decorators rasos, quatro alternativas, `java.io` deveria ser uma classe só
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mixins quebram encapsulamento; decoradores componíveis como alternativa, sem discutir o custo
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — decorar em vez de herdar quando a classe é final
