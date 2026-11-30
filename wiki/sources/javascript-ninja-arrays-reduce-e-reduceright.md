---
type: source
title: "Arrays: reduce e reduceRight (JavaScript Ninja, semana 14, vídeo 01)"
aliases: ["JavaScript Ninja reduce", "JS Ninja reduce", "JS Ninja reduceRight", "01 - reduce() e reduceRight()"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, reduce, reduceright, acumulador, callback, programacao-funcional, imutabilidade]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-reduce-e-reduceright.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Arrays: reduce e reduceRight (JavaScript Ninja, semana 14, vídeo 01)

## TL;DR

Primeiro vídeo da semana 14 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], gravado depois da revisão do desafio da semana 13. Continua os métodos de [[wiki/concepts/array|array]] com callback depois de [[wiki/sources/javascript-ninja-arrays-map-e-filter|map e filter]] ([[wiki/concepts/funcao-de-ordem-superior]], [[wiki/concepts/programacao-funcional]]).

- **`reduce(fn, inicial)`** "reduz" o array a "um único item", sem mudar o original ([[wiki/concepts/imutabilidade]]). O callback recebe primeiro o **acumulado**, depois o valor atual, o índice e o array.
- **Passo a passo:** `[1, 2, 3, 4, 5].reduce((acumulado, atual) => acumulado + atual, 0)` dá 1, 3, 6, 10 e 15.
- **Sem valor inicial**, o primeiro item vira o acumulado e a primeira volta já começa no segundo (índice 1). O resultado é o mesmo 15. O inicial "não é obrigatório", mas "em alguns momentos pode ser necessário".
- **Com strings**, o `+` concatena ([[wiki/concepts/string]]): um array com as letras do nome vira o nome completo.
- **`reduceRight`** faz o mesmo "da direita para a esquerda": o nome sai invertido. Com soma o resultado não muda; "faria diferença [...] se usasse exponenciação".
- **Próximo:** "mais alguns métodos do objeto array". O seguinte é [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]].

## Key Claims

### reduce

- "Como o nome já diz, basicamente o que ele faz é reduzir o array."
- Os itens podem ser de qualquer tipo: "podem ser funções, podem ser objetos". Números aparecem "para facilitar", e objetos e funções ficam para depois.
- "Ele também não modifica o array principal." Diferente de `map` e `filter`, "eles não retornam array. Eles, na verdade, retornam um número, reduzindo [...] todos esses itens do array [a] um único item."
- "Ele recebe dois parâmetros: uma função de redução e um segundo parâmetro, que pode ser um valor inicial da redução."
- A diferença para os outros métodos está nos parâmetros do callback. O primeiro "é todo o valor acumulado", "o Y ele vai receber o valor atual, e depois vai ter o índice [...] e o próprio array" ([[wiki/concepts/callback-javascript]]).
- A demo `return acumulado + atual` dá 15.
- O inicial 0 entra como acumulado da primeira volta: "0 [...] mais o valor atual, que é 1. Isso vai dar um." Depois vêm 1 + 2 = 3, 3 + 3 = 6, 6 + 4 = 10 e 10 + 5 = 15. "Ele passa por todos os itens."
- Sem o inicial, "o valor acumulado vira o primeiro item, e o valor atual, o segundo item", e o índice "acaba se tornando mais um". O resultado continua 15.

### reduce com strings

- Com um array de letras do nome, "ele vai pegar cada item e vai concatenar um com o outro [...] e vai trazer o meu nome completo".
- Na comparação com um método já visto, que a legenda não deixa identificar (provavelmente `join`, ver Open Questions), "se ele utilizar números [...] é simplesmente concatenar os números [...] Ele não vai somar."
- "Todos os itens do array, quero fazer alguma coisa com eles."

### reduce × every e some

- "O every e o some [...] fazem praticamente a mesma coisa que o reduce, mas [...] retornam true ou false, e pode ser que eles não passem por todos os itens do array. O reduce vai passar sempre por todos os itens."

### reduceRight

- "O mesmo esquema que o reduce. Só que [...] ele vai fazer da direita para a esquerda." Os parâmetros são os mesmos.
- Com as letras, "ele vai mostrar o meu nome invertido".
- Com 1, 2, 3, 4 a soma dá o mesmo valor. "Faria diferença, por exemplo, se usasse exponenciação ou qualquer coisa do tipo."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.5 e batem.

1. **"Retornam um número" vale só para a demo.** `reduce` devolve o que o callback devolver: número, string, objeto ou array. A própria aula mostra isso com o nome, que vira string. `[external]` Por isso `reduce` também agrupa e monta objetos ([[wiki/concepts/metodos-de-array-javascript]]).
2. **Array vazio sem valor inicial lança erro.** `[].reduce((a, b) => a + b)` dá `TypeError: Reduce of empty array with no initial value`. `[].reduce(fn, 0)` dá 0. Com um único item e sem inicial, o callback nem roda: `[7].reduce(fn)` devolve 7 (verificado) ([[wiki/concepts/pitfalls-de-linguagem]]).
3. **Objetos pedem valor inicial.** `[{p: 2}, {p: 3}].reduce((s, o) => s + o.p, 0)` dá 5. Sem o 0, o primeiro acumulado é o próprio objeto e o resultado é `'[object Object]3'` (verificado). É o caso do "em alguns momentos pode ser necessário".
4. **Inicial 0 com strings.** `reduce((a, b) => a + b, 0)` sobre as letras dá `'0Fernando'`, e `reduceRight` dá `'0odnanreF'`. O 0 vira texto (verificado). Na aula, "o valor acumulado vai ser um zero" só faz sentido se o 0 foi passado; sem ele, o acumulado do `reduceRight` começa no último item.
5. **Ordem só importa em operação não associativa.** `[1, 2, 3, 4].reduce((a, b) => a - b)` dá -8, e `reduceRight` dá -2. Com `**`, `[2, 3, 5]` dá 32768 e 15625 (verificado) ([[wiki/concepts/operadores-aritmeticos-javascript]]). Somar inteiros dá o mesmo resultado nas duas direções. `[external]` Com ponto flutuante a ordem pode mudar o último dígito: `[0.1, 0.2].reduce((a, b) => a + b, 0)` dá `0.30000000000000004` (verificado).
6. **every e some não são "a mesma coisa que o reduce".** Os três percorrem o array com um callback. Só `reduce` carrega um acumulado entre as voltas; `every` e `some` param no primeiro resultado que decide ([[wiki/sources/javascript-ninja-arrays-foreach-every-some]]).
7. **Buracos.** `reduce` pula posições vazias: `[1, , 3].reduce((a, b) => a + b)` dá 4 (verificado) ([[wiki/concepts/array]]).
8. **Semana 14 é inferida.** Vem de "a revisão do desafio da semana 13" na abertura e do prefixo `01 -` do arquivo.
9. **Legenda.** Trocas principais:
    - **Abertura:** "da Silva"→Daciuk; "Rui"→array; "métodos diarreia"→métodos de array; "ruídos"→reduce.
    - **array:** "Harry"/"Rei"/"rei"/"REI"/"Warren"/"ai".
    - **reduce:** "doce"/"induz"/"deduz"/"Edu"/"idoso" (2×)/"Windows"/"Duce" (2×).
    - **reduceRight:** "do seu site" (várias)/"é do seu site"/"de juro do seu site".
    - **Outras:** "Mac"→map; "Phil"→filter; "hebreu"→every; "sangue"→some; "um o falso"→true ou false; "com cafeína"→concatena; "tentação de destruir"→concatenação de string; "metros"→métodos; "consolo apontou logo"→console.log.
    - Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/array]]
- [[wiki/concepts/funcao-de-ordem-superior]]
- [[wiki/concepts/programacao-funcional]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/string]]
- [[wiki/concepts/operadores-aritmeticos-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"O idiota"** (3×): é o método comparado ao `reduce` com strings, que converte para string e concatena números "sem somar". Provavelmente `join` (média) ou `toString` (baixa). **"Reduzir esse método e D converter pra esse timinho"**: provavelmente "juntar esses itens e converter pra string" (baixa).
- **"Eles não retornam o array com Kate também"**: talvez "como o concat" (baixa).
- **"O array não precisa especificamente ser cujo número está no no"**: provavelmente "ser só de números" (média). **"O objeto principal pertenceu ao array"**: talvez "precisa ser o array" (baixa).
- **"Ele devolveu o valor do 6"**: o resultado é 15; ilegível.
- **"Então 3 2 3 6"**: provavelmente "3 mais 3, 6" (alta).
- **"Ele simplesmente reduz para 23 o nosso nome completo"**: ilegível; não bate com nenhuma saída reproduzida.
- **"Além de 230 mil, reduceRight"**: provavelmente "além do reduce, tem o reduceRight" (média).
- **"Vou passar para tão alto"** e **"Pegar 1 0 d."**: ilegíveis.
- **"O mesmo esquema que te viu com o array, o Metro do RJ"**: talvez "o método reverse" (média), já que a saída é o nome invertido.
- **"Itens da realidade"**: provavelmente "do array" (média).

## Raw quotes

- "basicamente o que ele faz é reduzir o array"
- "ele é todo o valor acumulado"
- "O reduce vai passar sempre por todos os itens do array"
- "ele vai fazer da direita para a esquerda"
