---
type: source
title: "setTimeout vs setInterval (JavaScript Ninja, semana 21, vídeo 03)"
aliases: ["JavaScript Ninja setTimeout vs setInterval", "JS Ninja clearTimeout, clearInterval e data-js", "03 - setTimeout vs setInterval"]
date_created: 2026-12-01
date_updated: 2026-12-02
source_count: 0
tags: [javascript, navegador, assincrono, settimeout, setinterval, cleartimeout, clearinterval, timers, event-loop, data-attributes, dom, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-settimeout-vs-setinterval.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# setTimeout vs setInterval (JavaScript Ninja, semana 21, vídeo 03)

## TL;DR

Terceiro e último vídeo da semana 21 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 17,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Responde à pergunta do [[wiki/sources/javascript-ninja-settimeout|vídeo 02]]: por que o `setTimeout` recursivo no lugar do `setInterval` ([[wiki/concepts/settimeout-e-setinterval]]). Fecha com o desafio 21.

- **A diferença:** o `setTimeout` recursivo "só coloca na fila o próximo setTimeout quando aquele primeiro já foi executado"; o `setInterval` põe o callback no [[wiki/concepts/event-loop-performance-js|event loop]] a cada intervalo, haja o que houver na thread.
- **Recomendação:** "sempre que for utilizar, utilize o setTimeout recursivo"; `setInterval` só com "tempo grande" (um minuto). "A diferença deles é performance" (ver Precisões 1 e 2).
- **Não trava:** com o timer rodando 20 vezes, dá para selecionar texto e clicar, "porque é um evento assíncrona" ([[wiki/concepts/javascript-assincrono]]).
- **`clearTimeout(id)` e `clearInterval(id)`:** o `setTimeout`/`setInterval` devolve um id ("2, 5, 6, 7, 8" no console); guardado numa variável `temporizador`, ele é passado ao `clear*` no click de um botão "Parar cronômetro" ([[wiki/concepts/event-listener-javascript]]).
- **Nova boa prática: `data-js`.** Classe "só pro CSS"; para o JavaScript, um atributo `data-js` lido com `querySelector('[data-js="button"]')`, que "não vai causar efeito colateral nenhum" ([[wiki/concepts/atributos-data-html]], [[wiki/concepts/seletores-css]]). O `id` "cria uma global", assunto de uma próxima aula ([[wiki/concepts/window-e-bom]]).
- Desafio da semana 21 sobre eventos de formulário, `setTimeout` e `setInterval`.

## Key Claims

### A diferença

- "O setTimeout [...] executa apenas uma vez; no setInterval, [...] ele executa várias vezes, até que ele faça alguma coisa para parar."
- Demo do `setTimeout` recursivo: uma função `timer` com `console.log` do `counter` e um `if` que dá "o retorno" quando passa de 10; chega em 10 e para. A mesma função com `setInterval` e a chamada recursiva mantida trava o navegador; sem ela, o `setInterval` "não vai executar só dez vezes" e roda "pra sempre", e o `return` do `if` não o para.

### Performance

- "Não interessa se tem alguma outra coisa rodando na minha thread lá que vai demorar mais de um segundo"; o callback espera "essas outras coisas terminarem de rodar".
- "O setTimeout, ele só coloca na fila o próximo setTimeout quando aquele primeiro já foi executado." O `setInterval`, com "milhões de coisas executando [...] funções síncronas junto com funções assíncronas", segue pondo o timer na fila "a cada um segundo".
- "O setInterval [...] já chama várias vezes aquela função [...] a nossa performance vai ser pior se a gente utilizar o setInterval."
- "A recomendação é: [...] utilize o setTimeout recursivo." "Se for para tempo grande [...] um minuto [...] não tem problema você usar um setInterval." Para ter certeza de que a função "só vai executar mais uma vez [...] depois que ele já executou a primeira", `setTimeout`.

### Não trava

- Com parada em 20, "ele vai ficar 20 segundos executando"; com um parágrafo no body, "eu consigo selecionar meu parágrafo, eu consigo clicar no botão direito"; "é um evento assíncrona". O contador chega a 21 e para.

### data-js

- "Uma outra boa prática que vai começar a usar a partir de agora": o atributo `data-` do HTML5, que aceita "qualquer palavra, qualquer caractere alfanumérico [...] logo após o data-".
- Classe dá para pegar com `querySelector`, mas "o ideal é que a classe você deixe só pro CSS". O `id` "cria uma global [...] uma referência àquele elemento", a mostrar na próxima aula.
- "A gente vai tomar por padrão [...] o data-js para nomear o nosso item como se fosse um id": `document.querySelector('[data-js="button"]')`, "usei o colchetes aqui porque é um atributo". "Sempre que eu utilizar o data, eu vou tá utilizando no JavaScript", e "o data não vai causar efeito colateral nenhum no meu browser".

### clearTimeout e clearInterval

- "Existem alguns métodos também [para] parar de executar ou limpar o intervalo": `clearTimeout`, "para limpar o setTimeout, passando por parâmetro", e `clearInterval`, para o `setInterval`.
- `var temporizador;` e, dentro da função, `temporizador = setTimeout(timer, 1000)`. O `console.log(temporizador)` mostra números: "esse é o id do temporizador".
- `button.addEventListener('click', ...)` chama `clearTimeout(temporizador)`. Com a parada em 20, o clique para no 3: "não vai colocar na fila mais um setTimeout".
- Com `setInterval`, a atribuição sai da função ("o temporizador vai ser chamado de uma vez só"), o `if` sai ("não adianta"), e o click chama `clearInterval(temporizador)`.
- Guardar o id "é muito mais prático", porque "ele pode ter outros temporizadores na tela que eu não sei exatamente o número deles".

### Encerramento

- "O desafio da semana 21 já está lançado": mais eventos, "eventos de formulário", `setTimeout` e `setInterval`. Dúvidas por e-mail ou nos comentários.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic cobre os timers do Node; o navegador vem da MDN e da especificação HTML, marcado `[external]`. Testes no painel de navegador do app (Chromium), com uma página local servida por `python3 -m http.server` no scratchpad.

1. **É ritmo, não performance.** Verificado: com atraso de 50 ms e callback de 30 ms, o `setTimeout` recursivo começa em 0, 80, 160 e 241 ms (pausa de 50 ms **depois** de cada execução); o `setInterval` de 50 ms começa em 51, 100, 150 e 200 ms (mira o ritmo fixo). Nenhum dos dois roda duas vezes ao mesmo tempo, e o `setInterval` não empilha voltas atrasadas (verificado no [[wiki/sources/javascript-ninja-settimeout|vídeo 02]]). Escolha `setTimeout` recursivo quando a próxima volta deve esperar a anterior terminar (requisição de polling, trabalho de duração variável) ou quando o atraso muda; `setInterval` quando o ritmo importa e o callback é curto.
2. **"O setInterval já chama várias vezes"** não deixa a página mais lenta por si: cada volta é uma task curta. O que pesa é callback longo num intervalo curto, nos dois casos. A preocupação legítima por trás da recomendação: com uma requisição assíncrona dentro do `setInterval`, as respostas podem se sobrepor; o `setTimeout` agendado no fim da resposta evita isso.
3. **O id não é aleatório.** Verificado: três chamadas seguidas devolvem 1, 2 e 3. `[external]` É um inteiro positivo de uma lista **compartilhada** entre `setTimeout` e `setInterval`, por isso `clearTimeout` e `clearInterval` são intercambiáveis (verificado: `clearTimeout` parou um `setInterval`) ([MDN, setInterval](https://developer.mozilla.org/en-US/docs/Web/API/Window/setInterval)). Guardar o id continua sendo o único jeito confiável de cancelar o timer certo. No Node o retorno é um objeto `Timeout`.
4. **`return` não para o `setInterval`.** A aula mostra isso: o `if` "não adianta" dentro do intervalo, só o `clearInterval`. O `return` só funciona no `setTimeout` recursivo porque impede o próximo agendamento.
5. **"O id cria uma global" é verdade.** Verificado: um `<p id="paragrafo">` vira `window.paragrafo`, o mesmo nó do `getElementById` (acesso por nome no `window`, legado do HTML). `[external]` Depender disso é frágil: qualquer global com o mesmo nome o esconde. Ver [[wiki/concepts/window-e-bom]].
6. **`data-js` é convenção, não padrão.** `[external]` Qualquer `data-*` é válido; separar os ganchos do JavaScript das classes de estilo é uma prática comum (classes `js-*` são a variante). Verificado: `document.querySelector('[data-js="button"]').dataset.js` dá `'button'` ([[wiki/concepts/atributos-data-html]]). "Nenhum efeito colateral" vale para a aparência, mas o CSS pode selecionar o atributo também.
7. **Precisões já registradas:** "segunda thread", atraso mínimo e "evento assíncrona" (é um callback agendado, não um evento do DOM) estão nos vídeos 01 e 02.
8. **Legenda.** Trocas principais: "sexo está em Malta"/"site em Malta"/"site tem malta"/"set Mode"/"set Marte"/"site maldito"/"site Thermal tile"/"site temática coletivo" (setTimeout recursivo)/"set terremotos"/"site em balde"/"sistema"→setTimeout, "o site"/"site em"/"sétimo dia"/"setting"/"site UOL"/"site em dia"/"site inteiro"/"site internauta"/"site no intervalo"→setInterval, "que está em maltês"→clearTimeout, "o cliente"→clearInterval, "pedido"→id do, "Haiti"/"áudio"/"vídeo"/"Audi"→id, "Data Trace JS"/"Data teste"→data-js, "o processo S"→pro CSS, "Command ponto conhece Selecta"→document.querySelector, "consultório odontológico"→console.log, "coerciva"→recursiva, "golpe"/"20 Loop"→event loop, "cautela"/"carro"/"caos"→counter, "time"/"Taiwan"/"tema"/"termo"/"terminal"→timer, "Parar com o nome"→Parar cronômetro. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/settimeout-e-setinterval]]
- [[wiki/concepts/event-loop-performance-js]]
- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/atributos-data-html]]
- [[wiki/concepts/seletores-css]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/recursao]]

## Open Questions

- **"setTimeout"** e **"setInterval"** saem da legenda sempre como "site" mais alguma coisa; a escolha segue o contexto. Média nas ocorrências curtas ("o site", "site em", "site tem").
- **"clearTimeout"** (legenda: "que está em maltês"), **"clearInterval"** (legenda: "o cliente"), **"id do"** (legenda: "pedido"), **"o id"** (legenda: "o áudio", "o vídeo"), **"data-js"** (legenda: "Data teste"), **"pro CSS"** (legenda: "o processo S"), **"document.querySelector"** (legenda: "Command ponto conhece Selecta"), **"o counter em zero"** (legenda: "o caos em zero"), **"setTimeout recursivo"** (legenda: "site temática coletivo"), **"Parar cronômetro"** (legenda: "Parar com o nome"), **"timer"** (legenda: "Taiwan", "tema", "termo", "terminal"): média.
- **"um clique em que eu não vou querer estar mal tirei o temporizador"** e **"ele dê um click no meu temporizador"** (provavelmente `clearTimeout(temporizador)` e `clearInterval(temporizador)`), **"o clima interrogou o internauta Malt"** (talvez "o clearInterval ou o clearTimeout"), **"você internauta"**, **"você tinta e bola"**, **"para você está maluco também"** (talvez "para o setInterval também"): literais.
- **"o curso e já disse que o pequenino já"** (talvez "JavaScript Ninja"), **"uma aula"**, **"uma lógica conhecido"**, **"amanhã de um lugar para mim a mensagem ali"**, **"chegou o endereço"**, **"Malta aqui, chamado o timer"**, **"meter a mão"**, **"uma competição timer"**, **"depois que li que iria a minha função"**, **"Vou tirar o pessoal do daqui"**, **"no blog"**, **"se o cara não teve a menor ideia"**, **"no evento lá, leva"**, **"não estou atrás de lá o código"**, **"colocar o menu lá no clube"**, **"o seu jardim"**, **"o melhor clube"**, **"indicar o beque"** (talvez "de callback"), **"na 21 pixel"**, **"o ambiente mobile"**, **"admitiu optar"**, **"uma venda chamada"**, **"setTimeout estado"**, **"menor que 10 5"**, **"no dia 24"**, **"Então o eu ele era 21"**, **"em separado"**, **"parar para lamentar"**, **"data sim. Fernando"** (talvez `data-nome="Fernando"`), **"a data tradicional"**, **"a edição"**, **"O problema que tenho diz"** (talvez "de id"), **"no escritório"**, **"classe C é bem preenchido"**, **"eu vou votar na próxima aula"**, **"Isto é mau para uma variável"**, **"da conversa mole em pauta"**, **"do pecado da função"**, **"22 vezes"**, **"cada vez mais geral"**, **"avaliado"**, **"Vai que"**, **"uma ficha no vídeo"**, **"o Apple Watch"**: literais.
- A semana 22 não seguiu com eventos: abriu com propriedades e métodos de funções ([[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]); o `id` como global fica prometido para "a próxima aula".

## Raw quotes

- "ele só coloca na fila o próximo setTimeout quando aquele primeiro já foi executado"
- "o ideal é que a classe você deixe só pro CSS"
- "esse é o id do temporizador"
