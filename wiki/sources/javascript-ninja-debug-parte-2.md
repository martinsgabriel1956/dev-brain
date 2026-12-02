---
type: source
title: "Debug, parte 2 (JavaScript Ninja, semana 23, vídeo 02)"
aliases: ["JavaScript Ninja debug parte 2", "JS Ninja reduce passo a passo no debugger", "02 - Debug - parte 2"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, debugging, devtools, breakpoint, reduce, escopo, console, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-debug-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Debug, parte 2 (JavaScript Ninja, semana 23, vídeo 02)

## TL;DR

Segundo vídeo da semana 23 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Continua no exemplo `sum` com o [[wiki/entities/chrome-devtools|DevTools]] ([[wiki/concepts/breakpoint-de-depuracao]]).

- **Continuar:** a setinha azul (ou F8) vai até o próximo breakpoint; sem nenhum, a aplicação segue.
- **Ordem de parada:** com breakpoints nas linhas 5 e 9, para primeiro na 9 (a chamada) e depois na 5 (dentro de `sum`).
- **Onde dá para pôr:** a linha 1 (`function sum() {`) não pausa; a linha em branco não aceita breakpoint. Parado numa linha, ela "ainda não executou".
- **O `reduce` passo a passo:** breakpoint na linha 6 (dentro do callback) mostra acumulado 1 e item 21 na primeira volta, depois 22 e 32, depois 54 e 4. Sem valor inicial, o `reduce` usa os dois primeiros itens ([[wiki/concepts/metodos-de-array-javascript]]).
- **Console no escopo da pausa:** `Esc` abre o console embaixo; parado no breakpoint, ele enxerga as variáveis locais do callback. Fora da pausa, elas não existem ([[wiki/concepts/escopo-javascript]]).
- **Limpar o console:** botão ou atalho (Ctrl+L no Chrome).

## Key Claims

### Continuar e a ordem dos breakpoints

- "Como é que eu faço pra sair do debug? Eu clico na setinha em azul ou aperto F8. Ele vai para o próximo ponto. Bem, como eu não tenho mais nenhum ponto de debug, ele simplesmente sai."
- Com breakpoint na linha 9: "ele passa pela linha 9 antes de passar pela linha 5". Continuando, para na 5.
- "Ele não parou na linha 1 porque é o início de função. Então vou colocá-lo aqui na linha 2."
- "Sempre na linha que ele parar significa que ele executou a linha anterior. [...] Ele parou aqui, mas não executou ainda."
- Linha em branco: "eu também não consigo colocar. Somente em linhas que tenham alguma coisa."

### O reduce passo a passo

- Na linha 6, na primeira chamada: "o valor acumulado é igual [a 1], o valor do item é igual a 21".
- "Quando você não passa esse valor [padrão], acontece que ele utiliza os dois primeiros itens do array: faz o primeiro seu valor acumulado e o segundo seu valor do item."
- Segunda chamada: acumulado 22, item 32, porque "o retorno dele vai para o valor acumulado". Terceira: acumulado 54, item 4. Depois o fluxo volta à linha 9 e o console mostra 58.
- "Os breakpoints [...] vão ajudar a gente bastante em entender esses casos", em que a função "faz por conta própria essa passagem de valores".

### O console dentro da pausa

- "Quando eu estou parado no debug, eu consigo [...] apertando Esc, ele abre aqui pra mim o console", com acesso às globais e "também acesso às variáveis locais".
- Fora da pausa, chamar a variável do callback dá erro: ela está "dentro do meu método, no reduce, [...] minha função de callback".
- Parado na linha 6, a variável local tem "o valor [...] de 21"; avançando, 54 e 4. "Ele só está disponível quando eu estou parado lá com o breakpoint", porque "ele é local; só existe aqui dentro".
- Para limpar o console: o botão ou um atalho com Ctrl.

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na lang-dynamic para o depurador do navegador. Precisões `[external]` pela documentação do Chrome DevTools e pela MDN, sem fetch; demo do `reduce` no Node 22.23.

1. **Reduce verificado:** `Array.prototype.reduce.call(arguments, (a, i) => a + i)` com `(1, 21, 32, 4)` chama o callback três vezes: (1, 21), (22, 32), (54, 4), e devolve 58. Sem valor inicial e com array vazio, lança `TypeError` ([[wiki/concepts/metodos-de-array-javascript]]).
2. **Linha 1 não pausa** porque a declaração de função não é um passo de execução: ela é içada na criação do escopo ([[wiki/concepts/hoisting-javascript]]). A primeira linha executável do corpo é a 2 `[external]`.
3. **Console na pausa avalia no frame selecionado do Call Stack.** Clicar em outro frame muda o escopo que o console enxerga `[external]`. O nome das variáveis do callback não sai da legenda ("Leiria", "Moleira", "goleiro"); ver Open Questions.
4. **"Saiu da função, a variável não existe":** é escopo léxico. Uma closure que a capture a mantém viva, mas o console fora da pausa continua sem acesso pelo nome ([[wiki/concepts/escopo-javascript]]).
5. **Limpar:** Ctrl+L no Chrome (Cmd+K no Mac) ou `console.clear()` (vídeo 03) `[external]`.
6. **Legenda:** "bitcoins"/"brincos pois"/"BRIC pode"/"branco pode"→breakpoint(s), "debate"/"Big Bang"/"banco"→debug, "site em azul o aperto feito"→setinha em azul ou aperto F8, "Windows"→reduce, "qual beco"→callback, "Harry"/"rei"→array, "on demand"→no debug, "Banco do Brasil"→debugger do browser, "controle"→Ctrl. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/chrome-devtools]]: a ferramenta.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/breakpoint-de-depuracao]]
- [[wiki/concepts/debugging]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/escopo-javascript]]

## Open Questions

- **Os nomes das variáveis do callback:** a legenda dá "Leiria", "Moleira", "que eu me lembre", "goleiro", "goleiro Felipe". Pelo contexto, um é o acumulado e outro o item; ficaram literais.
- **"F8"** (legenda: "feito"), **"sair do debug"** (legenda: "série de debates"), **"linha nove, no console.log"** (legenda: "nova no console eu conto logo"), **"sum"** (legenda: "sendo que"), **"debugger do browser"** (legenda: "Banco do Brasil"): média.
- **"Bom saber que o browser... O browser, portanto, nessa mensagem"** e **"vou dar um show pra ele não mostrar mais"** (talvez fechar o aviso da extensão), **"parar de lembrar que ele disse dia"**, **"pra si próprio um pouco banco"**, **"Porque quem faz isso"**, **"onde ele tem 20 pontos"**, **"não vou mentir, não para estar"**, **"para atualizar, o áudio, ele pode na linha 2"**, **"a bolinha que ele tiver"**, **"ao acumular é o item 21"**, **"deixou passar em branco"**, **"eu 22 sei"**, **"no modo aqui"**, **"vendê-lo novamente"**, **"nesse troço de novo, que não era pra ter caído"** (talvez a extensão do Chrome), **"em cada site"**, **"não tem mais tempo na tela"**, **"no reduce, sete, minha função de callback doidos"**, **"a salinha"**, **"há valor de 54, e o valor tem agora quatro"**, **"a parte elétrica"**, **"ele implicava fazer vários comandos"**: literais.

## Raw quotes

- "sempre na linha que ele parar significa que ele executou a linha anterior"
- "ele só está disponível quando eu estou parado lá com o breakpoint"
