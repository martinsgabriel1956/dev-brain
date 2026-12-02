---
type: source
title: "Percorrer DOM, atributos (JavaScript Ninja, semana 26, vídeo 06)"
aliases: ["JS Ninja getAttribute setAttribute", "JS Ninja className", "JS Ninja parseInt parseFloat atributos", "06 - Percorrer DOM - Atributos"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, atributos, getattribute, setattribute, classname, getter, setter, parseint, parsefloat, data-attributes, palavra-reservada, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-dom-atributos.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Percorrer DOM, atributos (JavaScript Ninja, semana 26, vídeo 06)

## TL;DR

Último vídeo da semana 26 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 8 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Duas formas de mexer em atributos ([[wiki/concepts/atributos-vs-propriedades-dom]]) e um desvio por conversão de números.

- **Atributo padrão como propriedade:** `el.value`, `el.id` e `el.className`. É `className` e não `class` porque `class` é palavra reservada.
- **[[wiki/concepts/getter-e-setter-javascript|Getter e setter]]:** `main.className` lê; `main.className = 'ross'` troca a classe inteira.
- **`getAttribute('nome')`:** qualquer atributo, inclusive os não padronizados como `data-js`, e devolve sempre string.
- **Somar atributos numéricos:** `'1' + '2'` concatena. Converter com `+`, `parseFloat` (mantém decimais: 1 + 2.2 = 3.2) ou `parseInt(valor, 10)` (descarta a parte decimal).
- **`setAttribute('nome', valor)`:** modifica um atributo ou cria se não existe (`data-js2`).
- Lança o desafio da semana 26.

## Key Claims

### Atributos como propriedades

- "Os atributos padrão de HTML [...] a gente pode utilizar eles como propriedades dos próprios elementos", como o `elemento.value` "dos inputs, dos botões" já visto.
- `data-js` "não é um atributo padrão do HTML. Ele é um padrão do HTML5, o data-attributes, só que ele não é um atributo padronizado" ([[wiki/concepts/atributos-data-html]]).
- "Eu não utilizo a palavra class, porque a palavra-chave class é uma palavra-chave reservado na linguagem JavaScript, que vai ser utilizada [...] na próxima versão [...] Então os navegadores [...] implementou como className."
- "Assim eu consigo pegar qualquer atributo que seja padrão HTML."

### Getters e setters

- "Esses atributos são getters e setters." `main.className = 'ross'`: "não tenho mais a classe main, porque ele substituiu a classe".
- "Quando você usa a atribuição, o sinal de igual, ele vira um setter [...] quando você não usa o sinal de igual, você só usa o nome dele, ele vira um getter."

### getAttribute

- "Você pode passar [...] exatamente o nome do atributo como ele é na tag HTML. [...] Você não vai utilizar uma palavra-chave reservada da linguagem como propriedade", porque é uma string.
- `main.getAttribute('data-js')` devolve o valor do `data-js`.
- "O getAttribute, ele retorna sempre string." Com `data-number="1"` e `data-number2="2"`, somar "não vai somar; concatenar os valores".

### parseFloat e parseInt

- Converter "utilizando o sinal de mais" é uma das formas ([[wiki/concepts/operadores-unarios-javascript]]).
- "Duas funções que você não viu ainda": `parseFloat` "converte um número que pode ter casas decimais"; com `2.2`, a soma dá `3.2`.
- `parseInt`, "passando sempre o segundo parâmetro aqui, 10 [...] que vai representar que são números decimais", "vai sempre pra inteiro": "vai ignorar o número quebrado".

### setAttribute

- "Você pode criar um atributo novo, você pode modificar o valor de um atributo", inclusive "parâmetros que não são padrões do HTML".
- `main.setAttribute('data-js', 'main-attribute')` muda o valor; `setAttribute('data-js2', ...)` "cria pra você, se não existir esse atributo".

### Fecho

- "O desafio da semana 26 já está lançado." Dúvidas por e-mail; "me marcar nos pull requests".

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para o DOM. Precisões `[external]` pelo DOM Standard, pela especificação ECMAScript e pela MDN; demos no Chrome 156.

1. **`class` já não era "da próxima versão".** Era *future reserved word* desde o ES1; virou sintaxe no ES2015. No ES3, palavra reservada não podia ser nome de propriedade com ponto, por isso o DOM escolheu `className` (e `htmlFor` para `for`). Desde o ES5 `el.class` é sintaxe válida, mas não existe: verificado `typeof main.class` → `"undefined"`.
2. **Propriedade nem sempre espelha o atributo.** Verificado: depois de digitar, `input.value` é `"digitado"` e `getAttribute('value')` continua `"padrao"` (o atributo vira `defaultValue`). `a.href` devolve a URL absoluta (`http://127.0.0.1:8765/x`) e `getAttribute('href')` o texto escrito (`/x`) ([[wiki/concepts/atributos-vs-propriedades-dom]]).
3. **`getAttribute` devolve `null` se o atributo não existe**, não string vazia (verificado). Por isso `hasAttribute` (vídeo 03) existe.
4. **`setAttribute` converte para string.** Verificado: `setAttribute('data-number', 1)` e depois `getAttribute` → `"1"` (`typeof` `"string"`); um objeto vira `"[object Object]"`.
5. **Números verificados:** `'1' + '2.2'` → `"12.2"`; `+'1' + +'2.2'` → `3.2`; `parseFloat` → `3.2`; `parseInt('1', 10) + parseInt('2.2', 10)` → `3`. `parseInt` lê o prefixo numérico (`'12px'` → 12), `+` exige a string inteira numérica (`'12px'` → `NaN`) ([[wiki/concepts/operadores-unarios-javascript]]).
6. **Para `data-*` há `dataset`.** `el.dataset.number2` lê o `data-number2` (verificado: `"2.2"`, também string). E para classes, `classList` ([[wiki/concepts/classlist-javascript]]) evita o problema do `className = 'ross'` apagar as outras classes.
7. **Legenda.** Trocas principais: "Haiti"/"classe nem"/"nem"→className, "Clécio"/"que cresce"→class, "elementos pontuais de"/"Porto Velho"/"velho"→value, "mulheres sérias"/"diferentes e sérios"→getters e setters, "servo"→setter, "gari"→getter, "diet et Bildt"/"antiético"/"Gate e atributos"/"grande atributo"→getAttribute, "estilingue"/"historinha"→string/stringzinha, "mais fortes"/"de fonte"/"forte"→parseFloat, "tempo inteiro"/"paciente"/"passo seguinte foi"→parseInt, "sete atributos"/"cérebro do atributo"/"certo atributo"→setAttribute, "bem tratado até essa data"→main-attribute, "data já esses S2"→data-js2, "marcados por recursos"→marcar nos pull requests. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/atributos-vs-propriedades-dom]]
- [[wiki/concepts/getter-e-setter-javascript]]
- [[wiki/concepts/atributos-data-html]]
- [[wiki/concepts/operadores-unarios-javascript]]
- [[wiki/concepts/classlist-javascript]]
- [[wiki/concepts/dom]]

## Open Questions

- **"elemento.value"** (legenda: "elementos pontuais de"), **"class no main, e tenho"** (legenda: "conhece bem eu tinha"), **"do HTML5, o data-attributes"** (legenda: "do HTML 5 rodadas atrás sim"), **"console.log"** (legenda: "começar o Fotolog"), **"o className"** (legenda: "o Haiti"), **"linguagem JavaScript"** (legenda: "linguagem de script"), **"getters e setters"** (legenda: "diferentes e sérios", "mulheres sérias"), **"main.getAttribute, data-js"** (legenda: "a data para sim ir atrás de ti a idade do GPS"), **"data-number, vou colocar"** (legenda: "da data não vai ser colocado"), **"10"** (legenda: "peço"), **"main-attribute, setAttribute"** (legenda: "bem tratado até essa data"), **"me marcar nos pull requests"** (legenda: "me marcados por recursos"): média.
- **"igual a Rose"** (na demo, provável `'ross'` ou outra string), **"de mim pra você"**, **"tive classe almoço"**, **"ao invés de main, inevitável"**, **"Não é isso que ele está valendo"**, **"É um pouco"**, **"nada acontece"**, **"mas melhor, assim"**, **"pode lá no 29 baixar o desafio"**, **"Abra uma baixando do vídeo, que eu comento no teu post quais"**: literais.

## Raw quotes

- "Quando você usa a atribuição, o sinal de igual, ele vira um setter."
- "O getAttribute, ele retorna sempre string."
- "O desafio da semana 26 já está lançado."
