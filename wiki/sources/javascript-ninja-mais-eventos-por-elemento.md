---
type: source
title: "Mais eventos por elemento (JavaScript Ninja, semana 25, vídeo 03)"
aliases: ["JavaScript Ninja removeEventListener", "JS Ninja listeners cumulativos", "JS Ninja eventos de formulário", "03 - Mais eventos por elemento"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, eventos, addeventlistener, removeeventlistener, onclick, referencia, input, keyup, keydown, change, formulario, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-mais-eventos-por-elemento.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Mais eventos por elemento (JavaScript Ninja, semana 25, vídeo 03)

## TL;DR

Terceiro e último vídeo da semana 25 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 18 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Lança o desafio 25.

- **Listeners cumulativos:** dois `addEventListener('click')` no mesmo `a` disparam os dois, em ordem. O método "vai fazer uma fila" ([[wiki/concepts/event-listener-javascript]]).
- **`onclick` como propriedade:** o jeito "antigo" (`link.onclick = fn`) é atribuição, e o segundo sobrescreve o primeiro ([[wiki/concepts/eventos-inline-html]]).
- **`removeEventListener` e a função `off`:** exige o mesmo elemento, o mesmo tipo e **a mesma função**. Com função anônima não remove nada, porque "uma função, ela é um objeto" e cada literal é outro objeto ([[wiki/concepts/valor-e-referencia-javascript]]). Daí extrair o callback para uma função nomeada (`handleClick`).
- **Eventos de formulário:** `input` (HTML5, a cada alteração), `keyup` (ao soltar a tecla), `keydown` (ao apertar, repete se segurar) e `change` no `select`. Dentro do callback, `this.value` é o valor do campo ([[wiki/concepts/eventos-de-formulario-e-teclado]], [[wiki/concepts/this-javascript]]).
- **Desafio 25:** treinar os eventos da lista da MDN.

## Key Claims

### Cumulativos

- Com "Clicou no a" e um segundo listener "Novo evento, clicando aqui" no mesmo link: "Você acha que esse evento aqui vai disparar de novo [...]? Ou você acha que esse de baixo aqui sobrescreveu o de...?" Saem os dois: "os eventos, no caso utilizando o addEventListener, eles são cumulativos."
- Aparte de boa prática: "não deixe código comentado [...] Se você for comentar, apague ele de uma vez."

### onclick sobrescreve

- "Antigamente você podia atrelar eventos dessa forma": `link.onclick = function () {...}`. Com dois, "ele vai ativar o segundo evento de click, mas ele não ativou o primeiro [...] eu estou sobrescrevendo o evento". "Você não consegue colocar dois eventos no mesmo elemento."
- O `addEventListener` "consegue enfileirar os eventos [...] porque é um método. Eu não estou atribuindo [...]; estou simplesmente executando um método."

### Remover

- "No lugar do add a gente vai utilizar o remove." A função `off(element, event, callback)` espelha o `on` com `removeEventListener`.
- "Você precisa passar o mesmo elemento que está recebendo o evento, e exatamente a mesma função de callback." Com uma função anônima, o clique continua: "ele não funcionou o off".
- Motivo: "uma função, ela é um objeto em JavaScript. Eu não consigo removê-lo [...] se eu não passar o mesmo objeto." Com `handleClick` extraída, "o objeto é passado como referência [...] é exatamente o mesmo objeto".
- Sem passar a função ("só um clique"), "ele vai funcionar da mesma forma, e não vai remover nenhum tipo de evento".
- Por isso "é importante a gente passar aqui nos eventos uma função assim externa [...] ao invés de passar direto uma função anônima": dá para atrelar e remover depois, "para não deixar pra lá daquele evento".

### Eventos de formulário

- `input`: "com HTML5, a gente tem um evento chamado input", disparado "quando você começa a digitar". `this` "representa o próprio elemento"; `console.log(this.value)` mostra o valor a cada tecla.
- `keyup`: ao soltar; "quando você pressiona, fica pressionado e só depois solta, aí ele vai mostrar no final". `keydown`: "quando você abaixa a tecla"; segurando, "ele está mostrando várias vezes". "Up é pra cima."
- `select` com opções 1, 2 e 3 e o evento disparado "quando eu mudo o valor": `this.value` é a opção escolhida. Exemplo: `document.querySelector('[data-js="input"]').value = this.value` copia a seleção para o input.

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para eventos do DOM. Precisões `[external]` pela MDN e pelo DOM Standard; demos no Chrome 156.

1. **Remover sem callback não é "ignorado": lança erro.** Verificado: `removeEventListener('click')` dá `TypeError: Failed to execute 'removeEventListener' on 'EventTarget': 2 arguments required, but only 1 present.` Na aula o link seguiu funcionando porque o script parou ali, com o erro no console.
2. **O `capture` também precisa bater.** Verificado: `removeEventListener('click', h, true)` não remove um listener registrado sem captura. `once` e `passive` não contam.
3. **Mesma função duas vezes não acumula.** Verificado: `addEventListener('click', h)` repetido com a mesma referência registra uma vez só; só funções diferentes se acumulam.
4. **Hoje há saídas sem guardar a referência:** `{ once: true }` remove depois da primeira execução, e `{ signal }` com `AbortController` remove vários listeners de uma vez com `controller.abort()`.
5. **`onclick` convive com `addEventListener`.** Verificado: um listener registrado e duas atribuições de `onclick` deram `h,2`; a propriedade só sobrescreve a si mesma. Para remover, `el.onclick = null` ([[wiki/concepts/eventos-inline-html]]).
6. **`this` no callback** é o `currentTarget` só em `function`; em arrow function é o do escopo externo. `event.currentTarget` funciona nos dois ([[wiki/concepts/this-javascript]]).
7. **Eventos de campo:** `input` cobre colar com o mouse, autocompletar e ditado, que o `keyup` não vê; em teclado, `keydown` repete com `event.repeat === true`, e o `keypress` está obsoleto. Num `select`, `change` dispara na escolha; num campo de texto, só ao perder o foco ([[wiki/concepts/eventos-de-formulario-e-teclado]]).
8. **Legenda.** Trocas principais: "Ulysses"/"ALICE NO"/"lixo"/"licenciamento"/"miliciano"→listener, "dia 20 disse"/"evento disse ele"/"evangelista negou"/"evento lista"→addEventListener, "Rio 20 lixo"/"removeu da lista"→removeEventListener, "renda ou clique"/"rendeu o click"→handleClick, "eu acredito que dois"/"rendeu 32"→handleClick2, "Office"/"Prof."→off, "Calvet"/"cabelo"/"Couber"/"cobertura"→callback, "disso Porto Velho"/"disco todo ano velho"→this.value, "implodiu"→input, "que app"/"que até"/"que está"→keyup, "seu léxico"/"site"/"flash"→select. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso; desafio 25.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: a lista de eventos para treinar na semana.

## Concepts

- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/eventos-inline-html]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/eventos-de-formulario-e-teclado]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/callback-javascript]]

## Open Questions

- **"posso remover os eventos do span e da div"** (legenda: "podem mover os eventos do espaço e da dívida"), **"esse de baixo aqui sobrescreveu o de"** (legenda: "esse debate aqui é sobre escreveu de"), **"ele: clicou no a"** (legenda: "ela só ficou lá"), **"Comentei o outro alert"** (legenda: "Comente outro alerta"), **"sobrescreve o todo"** e **"sobrescrevendo"** (legenda: "se escreve o todo", "escrevendo"), **"Qual o problema"** (legenda: "qualquer problema"), **"e então o segundo"** (legenda: "encontro segundo"), **"quando você passa um objeto"** (legenda: "quando o espaço um objeto"), **"Para o off, handleClick"** (legenda: "Para o Prof. arrendou o click"), **"eu removi o evento click"** (legenda: "eu vi o movimento click"), **"handleClick2"** (legenda: "Eu acredito que dois", "lhe rendeu 32"), **"atrelar"** (legenda: "atender", "até lá"), **"querySelector, data-js link"** (legenda: "coisa Selecta da atriz até esse limite"), **"data-js input"** (legenda: "data JS Putz"), **"só a função [on] e função off"** (legenda: "sua função é função off"), **"[keyup]"** e **"[keydown]"** (nomes que a legenda engoliu), **"pro data-js select"** (legenda: "Por trás do já está excelente"), **"document.querySelector"** (legenda: "como este ponto para você leitor"), **"do JS"** (legenda: "dos jovens"): média.
- **"os eventos de House"**, **"qualquer tipo de atividade"**, **"carro um código comentado"**, **"a função na C"** (talvez "anônima"), **"ou crie por lá"** (talvez "onclick pro a"), **"o vídeo que faltam"**, **"um blogueiro, um sério"** (talvez "um setter"), **"um evento de crédito por lá"**, **"você pode se tornar um evento"** (talvez "atrelar"), **"como quem tinha moda no evento"** (talvez "como que a gente remove o evento"), **"local função"**, **"escrito que a gente aprendeu"**, **"disse ele"**, **"por meses"**, **"André Figueiredo"**, **"nem pense que dá fazendo fazer"**, **"descobre que aquilo se"**, **"eu fui só o segundo"**, **"remover li"**, **"a primeira lei"**, **"dar um opinião ligando o 22"**, **"a ter uma função"**, **"o recurso a lista"**, **"que liquida"**, **"só para tê pois aqui"**, **"Eu voltei aqui um input"**, **"Todo dia tem o F. Agora tio. Ele tem o FB"**, **"o que ele quer porque até"**, **"pensar numa tecla"**, **"assaltado"**, **"o idiota"**, **"a diferença do carro"**, **"no final, é quando você clica"** (é o keydown), **"2, 0 e 3"**, **"select de Black Mesa"**, **"o evento, que o evento tem é quando"** (é o change), **"faz muito fixação de valores"**, **"que você leve 2"**, **"Cliquei não"**, **"dá uma maturidade legal"**, **"da modalidade no ano que vem"**: literais.

## Raw quotes

- "os eventos, no caso utilizando o addEventListener, eles são cumulativos"
- "Eu não estou atribuindo [...]; estou simplesmente executando um método."
- "uma função, ela é um objeto em JavaScript. Eu não consigo removê-lo [...] se eu não passar o mesmo objeto"
