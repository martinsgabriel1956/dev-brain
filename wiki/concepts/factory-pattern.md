---
type: concept
title: "Factory Pattern"
aliases: ["factory", "factory method", "simple factory"]
date_created: 2026-05-05
date_updated: 2026-12-17
source_count: 7
tags: [design-patterns, creational, factory, gof]
skill: tech-mentor-backend
status: stable
---

# Factory Pattern

Padrão [[creational-patterns|criacional]] que centraliza a lógica de criação de objetos em um único lugar, escondendo qual classe concreta é instanciada do código cliente.

## Como funciona

```typescript
class UserFactory {
  static create(type: string, id: string, name: string) {
    switch (type) {
      case "admin": return new AdminUser(id, name);
      case "moderator": return new ModeratorUser(id, name);
      default: return new RegularUser(id, name);
    }
  }
}

// Uso — sem saber qual classe concreta é criada
const user = UserFactory.create("admin", "1", "John");
```

## Quando usar

- O operador `new` aparece espalhado pelo código com condicionais repetidas
- O tipo do objeto a criar depende de contexto (configuração, parâmetro, estado)
- Quer centralizar logging, validação ou pooling de objetos

## Trade-offs

| ✅ | ❌ |
|---|---|
| Lógica de criação centralizada | Adiciona camada de abstração |
| Trocar implementação = mudar só a factory | Código cliente fica acoplado à factory |
| Logging/validação/pooling em um lugar | |

## Variações GoF

- **Factory Method**: subclasses decidem qual objeto criar (polimorfismo via herança)
- **Abstract Factory**: cria famílias de objetos relacionados
- **Simple Factory**: switch/if centralizado (não é GoF oficial, mas muito comum)

## Factory como segundo estágio de desacoplamento

[[wiki/sources/tres-estagios-de-acoplamento-observer-pattern-na-pratica]] usa Factory para isolar uma camada de jogo (`createGame()`) misturada com a camada de input. A função factory retorna um objeto com estado privado (`players`, `frutas`) e um método público (`multiplayer(command)`) — o código cliente (camada de input) passa a chamar só esse método, sem conhecer a implementação interna. Isso resolve o **estágio 1** de acoplamento (tudo misturado), mas não elimina o acoplamento por completo: a camada de input ainda conhece explicitamente o método `game.multiplayer` — é uma chamada estática (**estágio 2**). O próprio autor nota que [[wiki/concepts/dependency-injection]] tornaria essa dependência mais flexível (fácil de trocar/mockar), mas não a removeria — só o [[wiki/concepts/observer-pattern|Observer]] chega ao terceiro estágio, onde nenhum componente conhece o outro nem estaticamente.

## Factory como Mecanismo de Composition Root

[[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] usa Factory num papel diferente do catálogo acima: não para esconder qual subclasse é instanciada em runtime, mas para materializar a [[wiki/concepts/composition-root|composition root]] de Clean Architecture. Um `LoginFactory` conhece todas as implementações concretas de um componente de tela (validadores, cliente HTTP, implementação de autenticação) e monta o componente já injetado com elas — cumprindo, no frontend, o mesmo papel da quinta camada "Principal & Configuração" do livro de Robert Martin (ver [[wiki/concepts/clean-architecture]]).

## Factory function em JavaScript

Em [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]], uma função que monta e devolve `{ name: 'Fernando', lastName: 'Daciuk' }`, direto ou via `var`. `[external]` É a forma mínima de factory em JavaScript: sem classe nem `new`, cada chamada devolve um objeto novo (verificado no Node 22). A aula não usa o nome do padrão.

## Key Sources

- [[wiki/sources/sete-padroes-de-design-de-software]]
- [[wiki/sources/tres-estagios-de-acoplamento-observer-pattern-na-pratica]] — Factory como segundo estágio de desacoplamento (isolamento com chamada estática explícita), intermediário entre código "ameba" e Observer
- [[wiki/sources/seis-design-patterns-mais-usados-na-pratica]] — analogia do pedido numa pizzaria; exemplo de sistema de pagamentos (Pix/cartão/boleto) e `document.createElement` como factory nativa do browser
- [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] — Factory como mecanismo concreto de composition root (`LoginFactory`) numa tela Vue.js
- [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]]: JavaScript Ninja, semana 8, vídeo 02: função que retorna objeto literal, uma factory function sem o nome
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: factory que gera o caso de uso com as implementações concretas
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — factory recusada por não representar nada real ([[wiki/concepts/objetos-elegantes|objetos elegantes]])
