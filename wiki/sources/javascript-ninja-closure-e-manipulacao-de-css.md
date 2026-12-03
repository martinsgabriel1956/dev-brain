---
type: source
title: "Closure e manipulação de CSS com style e classList (JavaScript Ninja, semana 30, vídeo 01)"
aliases: ["JS Ninja closure e CSS", "01 - Module Pattern - closure (semana 30)", "JS Ninja checkScope", "JS Ninja element.style"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, closure, escopo, iife, dom, css, classlist, es5, tech-mentor-frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-closure-e-manipulacao-de-css.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Closure e manipulação de CSS com style e classList (JavaScript Ninja, semana 30, vídeo 01)

## TL;DR

Primeiro vídeo da semana 30 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 20 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], que fecha lançando o "desafio da semana 30". O arquivo se chama "Module Pattern - closure", mas a aula tem duas partes: [[wiki/concepts/closure-javascript|closure]] (pré-requisito para voltar ao [[wiki/concepts/module-pattern|module pattern]]) e manipulação de CSS pelo JavaScript.

- **Closure = "escopo fechado".** Cada função cria seu escopo; o escopo é léxico. `checkScope` declara `scope = 'local scope'` e devolve uma função que retorna `scope`; chamada de fora, devolve `'local scope'`, não o `'global scope'` de fora.
- **Contador privado.** Um `counter` solto é compartilhado com qualquer função que o altere (outra função põe 50 e o `increment` segue de 50). Com `var increment = (function () { var counter = 0; return function () { return counter++; }; })()`, o `counter` fica preso no escopo da [[wiki/concepts/iife|IIFE]]: "o de dentro é sempre o mais próximo".
- **`element.style`:** atribuir o objeto `style` inteiro dá erro; cada propriedade vai separada (`div.style.width = '100px'`), em camelCase (`backgroundColor`), e vira estilo inline. "Não é uma boa prática", salvo casos como `display: none`. `setAttribute('style', '...')` também funciona.
- **[[wiki/concepts/classlist-javascript|classList]]:** o jeito recomendado: regras em classes no CSS, e o script usa `add`, `remove`, `toggle` e `contains`. Demo com `toggle('blue')` no clique.
- **Fecho:** semana que vem, "design patterns" e module pattern; testes logo depois.

## Key Claims

### Closure e escopo léxico

- "O JavaScript tem escopo léxico dentro da linguagem [...] cada função tem um escopo próprio, e a gente pode dizer que cada função do JavaScript cria uma closure [...] a closure não é função. Uma closure, na verdade, não é o escopo; é como se a gente pode dizer que closure significa escopo fechado."
- Uma variável declarada com `var` dentro da IIFE não existe fora: "vai dizer que esse scope não foi definido, porque esse scope só é lido dentro dessa função, porque eu utilizei o var".
- `checkScope()()` chamado "fora da função [...] ele retorna o 'local scope' [...] Ele trabalha com closures [...] a função interna, ela consegue guardar os valores tanto da função dentro dela como os valores que estão fora."
- Sombreamento: "essa variável no escopo de dentro está sobrescrevendo ali fora".

Reconstruído pela fala (verificado no Node 22):

```javascript
(function () {
  var scope = 'global scope';      // "global" só dentro da IIFE
  function checkScope() {
    var scope = 'local scope';
    function f() { return scope; }
    return f;                       // devolve a função, sem executar
  }
  console.log(checkScope()());      // 'local scope'
})();
console.log(typeof scope);          // 'undefined' fora da IIFE
```

### Contador: global compartilhado × closure

- "Porque counter, que [está] fora, está compartilhando escopo com essas duas funções aqui [...] Só que eu não sei se vai ter uma ou outra função de alguma outra biblioteca [...] que pode talvez afetar essa variável global [...] Então, por isso é ruim você utilizar variáveis nesse formato global assim" ([[wiki/concepts/poluicao-do-escopo-global]]).
- "Criar [...] uma variável chamada increment, que recebe uma função, só que, ao invés de receber uma função, a gente vai fazer ela receber uma IIFE [...] essa função vai executar [...] antes de atribuir o valor para increment."
- Duas IIFEs, dois `counter` independentes: "ele começa [a] incrementar a partir do 10. Ignora os outros."
- "Então essa é a ideia da closure, que você consegue ter esse escopo [...] na mão, de forma muito prática."

```javascript
var counter = 0;
function increment() { return counter++; }
function other() { counter = 50; }
other(); increment();               // 50: o global foi mexido por outra função

var increment2 = (function () {
  var counter = 0;                  // privado
  return function () { return counter++; };
})();
other(); increment2();              // 0; increment2() de novo → 1
```

### Manipulação de CSS com `style`

- "Uma das formas de manipular CSS é utilizando o elemento.style [...] Eles vão ser atribuídos de forma inline."
- Atribuir `div.style = ...` falha: "ele deu erro aqui, porque eu não posso setar propriedades style do HTMLElement". `console.log(div.style)` mostra "todas as declarações de estilo"; a saída é `div.style.width`, `div.style.background`.
- Propriedade com hífen: "você vai atribuir o backgroundColor ao invés do background-color."
- "Ele mantém os estilos padrão e coloca o estilo inline [...] Só que não é uma boa prática você fazer isso aqui. Às vezes você vai precisar [...] o display none, para esconder o elemento."
- Alternativa: `div.setAttribute('style', 'width: 100px; height: 100px; background: blue')`, que "vai aceitar essa string aqui como estilo daquele cara" ([[wiki/concepts/atributos-vs-propriedades-dom]]).

### classList

- "Você pode identificar classes do elemento utilizando o elemento.classList [...] Funciona como um array"; com três classes, `console.log(div.classList)` lista as três.
- As regras ficam no CSS (`.container` verde, 100px; `.blue`; `.red`): "eu não estou colocando style aí, eu coloquei classe."
- `contains` "vai verificar se existe [...] uma classe naquele elemento" e devolve `true`/`false`; `add('blue')` sobrescreve o estilo padrão; `add('red')` deixa o fundo vermelho.
- "Toggle vai fazer o quê? Se a classe blue já existir no elemento, ele remove. Se não existir, ele coloca." No clique, alterna; `remove('container')` tira a classe.

## Precisões e tensões com a wiki

`⚠️` Arquivo de referência não encontrado na skill lang-dynamic para escopo léxico, closure (só como causa de memory leak em `typescript-patterns.md`) ou IIFE; a parte de CSS/DOM é de tech-mentor-frontend (domínio secundário, nas tags). Precisões `[external]` de memória pela MDN (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures, https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style), sem fetch. Verificado no Node 22: `checkScope()()` → `'local scope'`, `typeof scope` fora da IIFE → `'undefined'`, o global mexido por outra função chega a 50 e o contador da IIFE recomeça do 0. Sem demo no navegador.

1. **"Closure significa escopo fechado" é meia-verdade.** Pela MDN, closure é a função **mais** o ambiente léxico onde foi criada. O nome vem de "fechar" as variáveis livres da função sobre esse ambiente ([[wiki/concepts/closure-javascript]]).
2. **O exemplo do `checkScope` mostra escopo léxico, não ainda a closure.** O `'local scope'` sairia mesmo que `f` fosse chamada dentro de `checkScope`. O que exige closure é `f` funcionar **depois** que `checkScope` terminou; o contador mostra isso melhor ([[wiki/concepts/escopo-javascript]]).
3. **"O de dentro é sempre o mais próximo"** é a resolução de nomes pela cadeia de escopos, com sombreamento (*shadowing*). A aula diz "sobrescrevendo"; nada é sobrescrito, o `scope` de fora continua `'global scope'`.
4. **Hoje, `el.style = '...'` funciona.** O CSSOM define `style` com `[PutForwards=cssText]`: atribuir uma string equivale a `el.style.cssText = '...'`; um objeto vira `'[object Object]'` e é descartado. O erro da aula ("which has only a getter", provável origem do "como mulher" da legenda) é de navegadores da época, em modo estrito. `[external]`, confiança média ([[wiki/concepts/cssom]]).
5. **camelCase tem alternativa.** `el.style.setProperty('background-color', 'red')` aceita o nome com hífen e é o único jeito de setar variáveis CSS (`--cor`) `[external]` ([[wiki/concepts/variaveis-css]]).
6. **"Funciona como um array".** `classList` é um `DOMTokenList`, *array-like* (já registrado em [[wiki/concepts/classlist-javascript]] pela semana 26 e pelo FrontPUSH). `toggle` devolve o booleano do estado final.
7. **Legenda.** Trocas principais: "desculpe"/"golpe"/"esculpe"/"escola"/"Desktop"→scope; "cheques"/"cheque esculpe"→checkScope; "cores"/"cláusula"/"coisa"/"cogitar"/"juiz"→closure; "filha"/"ideia"/"efeito"/"é f"/"wi fi"/"fila"/"fique"→IIFE; "contra"/"carro"/"caos"/"Foucault"/"comitê"/"quantia"→counter; "inclemente"/"inteiramente"/"infelizmente"→increment; "Wayne"/"lenta"→inline; "estádio"/"está eu"→style; "baixo grau de cola"→backgroundColor; "coleta de lixo"/"Class List"→classList; "jogou"/"jogo"/"título"→toggle; "Glasgow"→blue; "média"/"LED"→red; "site Buzzfeed"/"sete atributos"→setAttribute; "Fotolog"→console.log; "Rei"→array. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/closure-javascript]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/module-pattern]]
- [[wiki/concepts/classlist-javascript]]
- [[wiki/concepts/atributos-vs-propriedades-dom]]
- [[wiki/concepts/cssom]]
- [[wiki/concepts/dom]]

## Open Questions

- **"os 12 padrões de código"**: talvez "os design patterns"; literal.
- **"uma fantoche"**, **"uma função olho no chão"**, **"pode fazer um filme"**: o nome da segunda função do contador (talvez `otherFunction`); literais.
- **"ele vai retornar quatro, set"**: provavelmente a sequência 0, 1, 2, 3; literal.
- **"o valor de cautela"**, **"sei que vou começar isso agora"** (começar com 100?): literais.
- **"Raio X, grande déficit zero"**, **"Dia, você está em um ponto rate x"**, **"um Raio 100px"**: provavelmente `height` e valores de `background`; literais.
- **"tenho medo de vinho branco aqui"**, **"para a Alice"** (a lista?), **"como mulher"** (only a getter?): literais.
- **"eu disse. Ponto lixo, que diz no caso [...] Desse ponto quase dois pontos por toggle"**: o `div.classList.toggle` dentro do listener de clique; literal.
- **"espécimes de jogos exclusivos"**: talvez "design patterns do JavaScript"; literal.
- **Os outros vídeos da semana 30** não estavam na pasta de transcrições.

## Raw quotes

- "A gente pode dizer que closure significa escopo fechado."
- "Pois é: o de dentro é sempre o mais próximo."
- "Lembrando que eu não estou colocando style aí, eu coloquei classe."
