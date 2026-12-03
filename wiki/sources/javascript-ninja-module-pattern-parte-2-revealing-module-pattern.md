---
type: source
title: "Module pattern, parte 2: revealing module pattern e closure (JavaScript Ninja, semana 29, vídeo 02)"
aliases: ["JS Ninja revealing module pattern", "02 - Module Pattern - parte 2 (semana 29)", "JS Ninja closure"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, revealing-module-pattern, module-pattern, closure, escopo, es5, design-patterns]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-module-pattern-parte-2-revealing-module-pattern.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Module pattern, parte 2: revealing module pattern e closure (JavaScript Ninja, semana 29, vídeo 02)

## TL;DR

Segundo e último vídeo da semana 29 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 8 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], que lança o "desafio da semana 29". Continua a função `app` de [[wiki/sources/javascript-ninja-module-pattern]].

- **[[wiki/concepts/revealing-module-pattern|Revealing module pattern]]:** no fim da função, `return { getMessage: getMessage, replaceCEP: replaceCEP }`. "Ele vai revelar somente os métodos que a gente precisa"; o resto fica privado.
- **Executar já na exportação:** `window.app = app()` (em vez de `window.app = app`) faz `window.app` ser direto o objeto com os dois métodos, sem expor a função que monta tudo.
- **[[wiki/concepts/closure-javascript|Closure]], com nome:** `app.replaceCEP` chamado de fora ainda lê o `$inputCEP` que só existe dentro de `app`. "Uma função que consegue acessar todo o escopo que tem fora dela e consegue guardar esse valor."
- **Fecho:** closure é "bastante importante" e vai aparecer em exercícios, antes de começar testes em JavaScript. O curso "vai acabar passando de 30 aulas".

## Key Claims

### Revelar só o necessário

- "Outro método se chama module pattern também, mas ele é mais conhecido como o revealing module pattern. Por que revealing module pattern? Porque ele vai revelar somente os métodos que a gente precisa."
- "Eu quero fazer com que o método getMessage, replaceCEP, eles sejam métodos exportados [...] Eu posso simplesmente, no final da minha função [...] retornar dizendo que sempre que eu acessar o getMessage, ele acessa também a função getMessage."
- Com `window.app = app`, "o window.app, ele tem essa função [...] E se eu executar essa função, ela tem um retorno [...] eu tenho um objeto que tem dois métodos, que é o getMessage e o replaceCEP."

### Executar antes de exportar

- "Se você quiser que ela não tenha acesso a esses outros métodos aqui [...] você basicamente executa a função [...] no momento em que você for acessar o app, ele já vai retornar diretamente um objeto, porque você já está executando, passando o valor de retorno para o window.app."

Reconstruído pela fala:

```javascript
function app() {
  var $inputCEP = new DOM('[data-js="input-cep"]'); // privado
  // ... init, outras funções internas
  function getMessage(type) { /* ... */ }
  function replaceCEP(message) {
    return message.replace('[CEP]', $inputCEP.get()[0].value.replace(/\D/g, ''));
  }
  return { getMessage: getMessage, replaceCEP: replaceCEP };
}
window.app = app();
```

O seletor e o `.get()[0]` são ilustrativos (a lib DOM do desafio 28); a aula só diz que `replaceCEP` pega "o $inputCEP, certo, o valor dele, e faz o replace, trocando tudo aquilo que não for dígito".

### Closure

- "Sempre que você tem uma função JavaScript, ela cria um contexto. Quando você cria uma outra função dentro dela, essa outra função [...] [vai] ter acesso a tudo que está aqui dentro [...] e também é tudo o que está fora. E tudo o que ele chamar de fora, essa função, ela consegue guardar pra si. Esse conceito se chama closure."
- Demo: digita `123456` no campo, chama `app.replaceCEP` com uma mensagem com `[CEP]` no console, e o número aparece "ainda que eu não submeta. Por quê? Porque, como uma função replaceCEP, ele está dentro do app."
- "Ele consegue ter acesso àquele valor, ainda que eu não tenha acesso direto a ele [...] porque ele funciona exatamente com este conceito de closure, que em JavaScript é uma função que consegue acessar todo o escopo que tem fora dela e consegue guardar esse valor. Consegue esconder esse valor."

### Fecho

- "Esse conceito de closure é bastante importante [...] Vou passar alguns exercícios [...] para que a gente possa começar a olhar testes: como funciona testes, como fazer testes em JavaScript."
- "A gente vai acabar passando de 30 aulas mesmo; era para ser 30, mas não tem problema."
- "O desafio da semana 29 já está lançado."

## Precisões e tensões com a wiki

`⚠️` Mesma lacuna da skill lang-dynamic do vídeo 01 (closure só como causa de memory leak em `typescript-patterns.md`). Precisões `[external]` pela MDN (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures) e por Addy Osmani (https://www.patterns.dev/vanilla/module-pattern), de memória. Verificado no Node 22 com um `app` equivalente: o objeto retornado tem só as chaves expostas, `replaceCEP` lê o valor atual do `$inputCEP` privado, e `typeof $inputCEP` fora dá `'undefined'`.

1. **"Guardar pra si" é guardar a variável, não o valor.** A closure mantém o escopo vivo; por isso `replaceCEP` lê o que estiver no campo **no momento da chamada** (o `123456` digitado depois), não uma cópia de quando `app` rodou ([[wiki/concepts/closure-javascript]]).
2. **Não é "tudo o que está fora" em qualquer lugar.** O escopo é léxico: a função enxerga os escopos onde foi **escrita**, não os de quem a chama ([[wiki/concepts/escopo-javascript]]).
3. **"Revealing" segundo Christian Heilmann (2007).** Na definição original, todas as funções são privadas e o `return` final só aponta para as escolhidas, com nomes públicos que podem diferir dos internos. Custo conhecido: sobrescrever `app.replaceCEP` de fora não muda as chamadas internas, que continuam apontando para a função privada ([[wiki/concepts/revealing-module-pattern]]).
4. **Hoje.** Módulos ES fazem a mesma revelação com `export` por arquivo, e classes têm campos `#privados` (ES2022); o padrão sobra em código legado e em bundles gerados ([[wiki/concepts/module-pattern]]).
5. **Legenda.** Trocas principais: "Tiny"→Ninja; "da Silva"→Daciuk; "molde repetem"/"modelo Pet"/"Mode Pet"→module pattern; "o exílio em de PET"/"o envio em modo de Pet"→revealing module pattern; "Pet Mensch"/"Get imensas"/"o HTML"→getMessage; "replay CEP"/"Play CEP"/"replay sépia"/"replay serve"/"replay SIP"/"replay sempre"→replaceCEP; "imposto serve"→$inputCEP; "não foi dito"→não for dígito; "uma coisa"/"corrigiu"/"cláusula"/"Cloud"→closure; "Windows Photoshop"/"Windows 8"→window.app; "épico"/"IP"→app; "metros"→métodos; "suportados"→exportados. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/revealing-module-pattern]]
- [[wiki/concepts/module-pattern]]
- [[wiki/concepts/closure-javascript]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/encapsulamento]]

## Open Questions

- **"oito ou nove dias de um lugar"**, **"Imagine este pode ter"**, **"eu expliquei o window.app"** (exportei?): literais.
- **"por exemplo, WEP"**: a função interna citada como exemplo (talvez `replaceCEP`); literal.
- **"utilize novamente o ISP"**, **"no século XXI"**, **"estourar em branco"**: literais.
- **"está baixando no valor de click"**, **"meio de cinco métodos"**, **"esses outros métodos para data"**: literais.
- **"o sistema de modo direto"**, **"abra uma ficha lá no vídeo lambe"**: provavelmente o canal de dúvidas do curso; literais.

## Raw quotes

- "Porque ele vai revelar somente os métodos que a gente precisa."
- "E tudo o que ele chamar de fora, essa função, ela consegue guardar pra si. Esse conceito se chama closure."
- "O desafio da semana 29 já está lançado."
