---
type: source
title: "Traits e Mixins Não São OOP (Yegor Bugayenko, 2017)"
aliases: ["traits and mixins are not oop", "traits e mixins não são oop", "yegor mixins"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [oop, mixin, trait, ruby, java, encapsulamento, decorator, classe-utilitaria, elegant-objects, yegor-bugayenko, lang-dynamic]
skill: tech-mentor-backend
status: stable
source_file: /home/nemomartins/Documentos/new/dev-study/raw/traits-e-mixins-nao-sao-oop-yegor-bugayenko.md
source_url: "https://www.yegor256.com/2017/03/07/traits-and-mixins.html"
author: "Yegor Bugayenko"
date_published: "2017-03-07"
date_ingested: 2026-12-10
---

## TL;DR

Post de opinião de [[wiki/entities/yegor-bugayenko]] (7/3/2017) contra [[wiki/concepts/mixin-oop|traits e mixins]]. Com módulos Ruby, mostra três jeitos de dar a uma classe `Book` um procedimento de texto: [[wiki/concepts/classe-utilitaria]], módulo incorporado com `extend` e mixins empilhados com `include` que sobrescrevem `to_s` em cadeia via `super`. A objeção central: o mixin lê os atributos privados da classe hospedeira (`@title`) e faz suposições sobre a estrutura interna dela, o que viola o [[wiki/concepts/encapsulamento]] e cria [[wiki/concepts/acoplamento]] forte com o interior do objeto. A alternativa proposta é o [[wiki/concepts/decorator-pattern]] em forma de decoradores componíveis: visualmente parecido com empilhar mixins, mas cada camada só enxerga a interface da que embrulha, então o objeto fica pequeno e [[wiki/concepts/coesao|coeso]].

O raw não é tradução integral: a licença do blog proíbe copiar ou modificar os `.md` dos posts, então `raw/` guarda uma versão reescrita, com exemplos próprios (ver log).

## Key Claims

- **Traits e mixins não pertencem à OOP.** Com apoio em *Object Thinking* (David West), o autor diz que uma linguagem com esses recursos não deveria se chamar orientada a objetos. Trata trait e mixin como o mesmo problema, sem distinguir os dois. [confiança: é opinião do autor, não evidência]
- **Classe utilitária vs. módulo incorporado.** Chamar `TextUtils.caps(@title)` mostra de onde vem o método; chamar só `caps(@title)` esconde. O autor acha a segunda forma menos legível, mesmo mais curta, e independente da pureza OOP. [média: argumento de legibilidade razoável e verificável no código]
- **O exemplo com `extend` não roda.** `extend` no corpo da classe adiciona métodos à classe, não às instâncias; chamar `caps` de dentro do método de instância `print` dá `NoMethodError`. Verificado nesta wiki com o Ruby do sistema; seria preciso `include`. O argumento não depende disso. [alta, verificado] `[external]`
- **Mixins com `include` compõem comportamento em cadeia.** `include AbbrMixin, CapsMixin, PlainMixin` põe os módulos na cadeia de ancestrais nessa ordem; cada `to_s` chama `super` e transforma o resultado do seguinte. Sem o `include`, a classe imprime o título cru; com ele, `to_s` muda sem a classe mudar. Verificado: `ancestors` começa com `[Book, AbbrMixin, CapsMixin, PlainMixin]`. [alta]
- **O mixin enxerga tudo.** Os módulos leem `@title`, privado de `Book`, e têm acesso a todo o resto da classe. São "pedaços de código" injetados para deixá-la mais poderosa e complexa. [alta sobre o mecanismo em Ruby]
- **Mesma família de anotações, DTOs, getters e classes utilitárias.** Para o autor, todos desmontam o objeto e põem funcionalidade onde o objeto não vê. Liga com [[wiki/concepts/getters-e-setters]] e [[wiki/concepts/objeto-vs-estrutura-de-dados]]. [opinião, coerente com outros posts dele]
- **Violação de encapsulamento por suposição.** O módulo assume a estrutura interna da classe e assume que o programador vai lembrar dessas suposições quando ela mudar. Esse acoplamento com o interior privado gera código difícil de entender e manter. [média-alta: é o mesmo raciocínio de *feature envy* em [[wiki/concepts/acoplamento]]]
- **Decoradores componíveis como alternativa.** Exemplo Java com `new AllCapsText(new TrimmedText(new PrintableText(new TextInFile(...))))`. Parece com empilhar mixins, mas o decorador deixa o objeto pequeno e coeso e adiciona função *por cima*; o mixin deixa o objeto mais complexo. Liga com [[wiki/concepts/heranca-vs-composicao]]. [média: o ganho de encapsulamento é real; o custo do decorator não é discutido]
- **Conclusão: veneno.** Quem inventou mixins estava longe de entender o design OO. [opinião]

## Entidades Mencionadas

- [[wiki/entities/yegor-bugayenko]] — autor (página nova)
- David West (*Object Thinking*): citado, sem página própria na wiki

## Conceitos Relacionados

- [[wiki/concepts/mixin-oop]] — página nova; o alvo do post
- [[wiki/concepts/classe-utilitaria]] — página nova (stub); primeiro jeito mostrado
- [[wiki/concepts/metodo-estatico-e-testabilidade]] — a outra crítica da wiki a helpers estáticos
- [[wiki/concepts/encapsulamento]] — o princípio que o mixin quebra
- [[wiki/concepts/acoplamento]] — acoplamento com estrutura privada
- [[wiki/concepts/coesao]] — decorador mantém objetos coesos
- [[wiki/concepts/decorator-pattern]] — a alternativa
- [[wiki/concepts/heranca-vs-composicao]] — mixin é herança de implementação disfarçada; decorador é composição
- [[wiki/concepts/getters-e-setters]] — mesma família de alvos
- [[wiki/concepts/objeto-vs-estrutura-de-dados]] — DTOs e objetos desmontados
- [[wiki/concepts/programacao-orientada-a-objetos]] — a definição de OOP em disputa
- [[wiki/concepts/mixin-sass]] — homônimo de CSS, sem relação de mecanismo

## Contradições e Tensões com a Wiki

1. **Decorator sem custo vs. Ousterhout.** O post apresenta decoradores componíveis como solução sem contrapartida. [[wiki/concepts/decorator-pattern]] registra a crítica de Ousterhout (cap. 7): decorators tendem a ser rasos, com muitos métodos de repasse, e usados para cada recurso pequeno geram [[wiki/concepts/classite]]; o `java.io` empilhado é o exemplo dele. O exemplo do próprio Yegor (quatro camadas para ler e formatar um texto) é exatamente esse formato. Registrado em decorator-pattern.
2. **Motivo da crítica a helpers estáticos.** [[wiki/concepts/metodo-estatico-e-testabilidade]] critica o helper estático por testabilidade (não há ponto de substituição para mock). Yegor critica por pureza OOP e legibilidade, e no post chega a preferir a classe utilitária explícita ao módulo misturado. As duas críticas não se contradizem, mas medem coisas diferentes.
3. **Mixin como forma de composição.** Parte da literatura trata mixins/traits como alternativa à herança múltipla e como reuso horizontal [external: https://en.wikipedia.org/wiki/Trait_(computer_programming)]. O post não discute isso nem a diferença entre trait (sem estado, conflitos resolvidos explicitamente) e mixin. Registrado em [[wiki/concepts/mixin-oop]].

## Quotes Brutas Preservadas

> "Mixins do the opposite---they make objects more complex"

## Open Questions

- Traits sem estado (Scala, PHP, Rust) evitam a objeção? Se o trait só pode usar métodos abstratos que a classe declara, não lê atributos privados. O post não separa os casos.
- A crítica vale para `Comparable`/`Enumerable` em Ruby, onde o módulo só depende de um método público (`<=>`, `each`)?

## Notas da versão em raw

Raw reescrito, não traduzido: a LICENSE.txt de github.com/yegor256/blog exclui os `.md` dos posts da permissão e proíbe copiá-los, modificá-los ou publicá-los. A versão em `raw/` segue a ordem e os argumentos do post com texto e exemplos de código próprios (`Livro`, `Maiusculas`, `TextoCru`, `Abreviado`, `Titulo`). Os nomes de classes citados nesta página (`Book`, `CapsMixin`, `AllCapsText` etc.) são os do original, para quem for conferir lá.
