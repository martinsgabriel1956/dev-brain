---
type: concept
title: "Encapsulamento"
aliases: ["encapsulamento", "encapsulation", "information hiding"]
date_created: 2026-08-10
date_updated: 2026-12-10
source_count: 13
tags: [encapsulamento, separation-of-concerns, arquitetura, modularidade, backend, oop, invariante]
skill: tech-mentor-backend
status: draft
---

# Encapsulamento

Esconder os detalhes internos de uma unidade e expor apenas uma interface controlada de interação. A analogia usada em [[wiki/sources/monolito-modular-transicao-mvp-empresa-madura]]: uma classe expõe **getters e setters** definindo como o mundo externo interage com ela; um módulo de [[wiki/concepts/monolito-modular]] faz o mesmo via **contratos** — os outros módulos não chamam seus internals, só o que ele expõe. Anda junto com [[wiki/concepts/separation-of-concerns]] e materializa-se em [[wiki/concepts/hexagonal-architecture]].

## O objetivo real: proteger o estado, não esconder atributos

[[wiki/sources/encapsulamento-proteger-estado-invalido]] corrige um mal-entendido comum: encapsular **não é "esconder atributos"** — esconder é o *meio*, não o *fim*. O verdadeiro objetivo é **impedir que qualquer parte do sistema coloque o objeto num estado inválido**.

O exemplo em Java: uma classe `Product` com atributos `public` aceita silenciosamente `name = ""`, `price = -500` e `stock = -20` — o objeto entra em estado inválido e ninguém impede. Ao tornar os atributos `private` e forçar toda mutação a passar por métodos que validam as regras de negócio, o objeto **nunca** chega a um estado inconsistente:

```java
public void changePrice(double price) {
    if (price <= 0) throw new IllegalArgumentException("price must be greater than zero");
    this.price = price;
}
public void decreaseStock(int quantity) {
    if (quantity <= 0)      throw new IllegalArgumentException("quantity must be greater than zero");
    if (quantity > stock)   throw new IllegalArgumentException("insufficient stock");
    this.stock -= quantity;
}
```

Duas distinções que a fonte deixa explícitas:

- **`private` é a ferramenta; a regra de negócio dentro do objeto é o fim.** O ponto não é ocultar dados, é garantir que *toda* alteração passe pelas invariantes da própria classe.
- **Encapsulamento ≠ acesso.** Tornar os atributos `private` é o encapsulamento; getters/setters e a forma de programar depois são sobre *acesso* a esses atributos. Um `setPrice` que só atribui não protege nada — o que protege é o método de comando que valida (`changePrice`).

Uma classe que expõe só setters de atribuição, sem comportamento, é um [[wiki/concepts/modelo-de-dominio-anemico]] — o anti-padrão que o encapsulamento de verdade evita. Em sistemas com muitos desenvolvedores, essa proteção é **estrutural** (não dá para esquecer de validar), e por isso previne bugs difíceis de rastrear. Conecta diretamente com [[wiki/concepts/objeto-vs-estrutura-de-dados]]: a versão `public` era uma estrutura de dados disfarçada de objeto; a versão encapsulada é um objeto de verdade (comportamento + dados privados).

## Ousterhout: `private` não é ocultar informação

A nota da 5.1 de [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] separa o mecanismo do objetivo: `private` impede o acesso direto, mas getters e setters públicos deixam a natureza e o uso da variável "tão expostos quanto se elas fossem públicas". Isso discorda da analogia do início desta página, em que getters e setters definem a interface da classe. Converge com a seção acima por outro caminho: lá o setter não protege a invariante, aqui o getter não esconde a decisão de design. Caso do livro: `getParams()` devolvendo o `Map` interno de `HTTPRequest`. O princípio de Ousterhout tem página própria: [[wiki/concepts/ocultamento-de-informacao]]. A N.T. da 5.2 lembra que no Brasil "encapsulamento" muitas vezes nomeia o mesmo princípio, por isso o alias "information hiding" desta página.

## No JavaScript Ninja, semana 9, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-iife]], a IIFE "fecha um escopo local": o que está dentro não é visível fora. `[external]` Na era ES5, a IIFE que devolve um objeto (*module pattern*) era a forma de ter estado privado em JavaScript, antes de módulos ES e campos `#privados` ([[wiki/concepts/iife]]).

## Encapsulamento não é exclusivo da OO (Martin)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]], o exemplo de `point.h`: o header declara `struct Point`, `makePoint` e `distance`, e só o `.c` conhece `x` e `y`. O C++ precisou expor as variáveis-membro no header (o compilador precisa do tamanho da instância) e criou `private`/`protected`/`public` como remendo; JavaScript, Python e Lua quase não impõem encapsulamento. O argumento é sobre exclusividade da OO, não sobre o valor de encapsular.

## No JavaScript Ninja, semana 29 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]] e [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]], o encapsulamento chega com nome de padrão: a função `app` guarda variáveis e funções no próprio escopo e devolve um objeto com o que deve ser público ([[wiki/concepts/module-pattern]]). No vídeo 02, o [[wiki/concepts/revealing-module-pattern|revealing module pattern]] "vai revelar somente os métodos que a gente precisa", e quem usa `window.app` não alcança o resto. A privacidade vem de [[wiki/concepts/closure-javascript|closure]], não de palavra-chave.

## Ousterhout, cap. 19: evite getters e setters

A 19.6 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] vai além da nota do cap. 5: se for expor variáveis, getter e setter são melhores que campo público, mas o certo é não expor. São métodos rasos que poluem a interface; o uso excessivo em Java vem de tratar o padrão como bom em si. Página própria: [[wiki/concepts/getters-e-setters]]. Bate com a seção "O objetivo real" acima: o que protege é o método de comando, não o acessor.

## Mixins leem o interior da classe (Yegor Bugayenko)

Em [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]], o mixin Ruby lê `@title`, atributo privado da classe que o inclui, e tem acesso a tudo nela. [[wiki/entities/yegor-bugayenko]] chama isso de violação de encapsulamento por suposição: o módulo assume a estrutura interna e assume que alguém vai lembrar disso quando ela mudar. `private` não protege nada aqui, porque o código do [[wiki/concepts/mixin-oop|mixin]] passa a fazer parte da classe. Mesmo diagnóstico das seções acima: o que conta é quem depende do estado interno, não o modificador de acesso.

## Key sources

- [[wiki/sources/monolito-modular-transicao-mvp-empresa-madura]] — encapsulamento como isolamento de módulos via contratos
- [[wiki/sources/encapsulamento-proteger-estado-invalido]] — o objetivo real é proteger o estado contra estados inválidos; `private` é meio, invariante é fim; encapsulamento ≠ acesso
- [[wiki/sources/design-by-contract-video]] — invariantes de [[wiki/concepts/precondicao-poscondicao-invariante]] como formalização do estado válido a proteger
- [[wiki/sources/o-que-diferencia-pleno-de-junior-decisoes-legibilidade-modelagem]] — `Produto` com setters aceita `setPreco(-30)`; ver [[wiki/concepts/classe-como-conceito-de-dominio]]
- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — encapsulamento como um dos mecanismos com que a [[wiki/concepts/programacao-orientada-a-objetos|POO]] controlava o acoplamento
- [[wiki/sources/frontpush-spa-componentes-estrutura-app-js-componentizacao]]: FrontPUSH, React aula 05: componente encapsulado; o CSS importado no React é global por padrão
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]]: `private` ≠ ocultamento; getters e setters expõem a variável como se fosse pública
- [[wiki/sources/javascript-ninja-iife]]: JavaScript Ninja, semana 9, vídeo 03: IIFE como escopo privado (module pattern)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: encapsulamento perfeito em C (point.h); C++ o piorou; Martin dá zero ponto à OO
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: função app como módulo com estado no próprio escopo
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: revealing module pattern: só getMessage e replaceCEP públicos
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.6: getters e setters como métodos rasos; não expor estado
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mixin Ruby acessa atributos privados da hospedeira; encapsulamento violado por suposição sobre a estrutura interna
