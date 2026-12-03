---
type: source
title: "Conhecendo o objeto Math (JavaScript Ninja, semana 31, vídeo 06)"
aliases: ["JS Ninja Math", "06 - Conhecendo o objeto Math (semana 31)", "JS Ninja Math.random", "JS Ninja Math.max.apply"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, math, math-random, arredondamento, apply, es5, built-in-objects]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objeto-math.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Conhecendo o objeto Math (JavaScript Ninja, semana 31, vídeo 06)

## TL;DR

Sexto e último vídeo da semana 31 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], que lança o "desafio da semana 31". Tour pelo [[wiki/concepts/objeto-math-javascript|objeto Math]].

- **Math é objeto, não função:** os métodos são usados direto, como estáticos.
- **`Math.PI`**, para cálculos de circunferência (canvas, por exemplo).
- **`Math.abs`**: o valor positivo; exemplo de um contador regressivo que não pode ficar negativo.
- **Arredondamento:** `ceil` sempre para cima (10.2 → 11), `floor` sempre para baixo, `round` pela regra do ,5 (10.4999 → 10, 10.5 → 11).
- **`Math.sqrt`** (raiz quadrada, 9 → 3) e **`Math.cbrt`** (raiz cúbica, 27 → 3; 12 → 2,28...).
- **`Math.max` / `Math.min`** com quantos argumentos quiser; com array, `Math.max.apply(Math, numbers)` ([[wiki/concepts/call-e-apply-javascript]]).
- **`Math.random()`** entre 0 e 1; `Math.floor(Math.random() * 3)` dá 0 a 2 e `Math.ceil(...)` dá 1 a 3.
- **Fecho:** trigonometria fica para a documentação; desafio 31 baseado no projeto final; próximas aulas: módulos e testes, "mais umas duas ou três aulas".

## Key Claims

### Math não é construtor

- "Uma diferença que tem um objeto Math dos outros objetos em JavaScript: aquilo não é uma function [...] Ele é um objeto mesmo, não é uma função. Então todos os métodos dele você usa no formato de objeto estático."

### PI e abs

- "`Math.PI` [...] uma parte do PI, que é o 3,14 15 [...] quando a gente precisar fazer cálculo de circunferência [...] com um canvas."
- "O valor absoluto é o valor [...] positivo daquele número." Num contador regressivo que "vai chegar a menos 10 [...] um `Math.abs` desse, ele vai fazer com que o teu menos 10 se transforme em 10."

### ceil, floor e round

- O `ceil` "vai arredondar esse valor sempre para cima, ignorando qualquer tipo de arredondamento": 10.2 e 10.9 viram 11; 10.0 fica 10.
- `Math.floor` "vai arredondar sempre para baixo, e faz o contrário do ceil": 10.9 vira 10.
- `Math.round` "vai respeitar a regrinhas de arredondamento": "se for ponto 5 ou mais, ele vai arredondar pra cima"; 10.499999 vira 10.

### sqrt e cbrt

- "`Math.sqrt` [...] que é o square root, ou raiz quadrada [...] a raiz quadrada de 9, é 3."
- `Math.cbrt` "vai fazer a raiz cúbica": de 27, 3; de 12, 2,28.

### max, min e apply

- "Os parâmetros dele não são obrigatórios, mas ele aceita quantos parâmetros você quiser." `Math.max(1, 2, 3, 4, 8, -10)` dá 8; `Math.min`, -10.
- "O uso legal disso é que você pode utilizar [...] com o array, utilizando aquela tática [...] do apply [...] porque uma aceita o array como segundo parâmetro. O primeiro parâmetro você passa ao próprio Math."
- Os métodos do Math "são funções e métodos como qualquer outra função, que tem também as mesmas propriedades" (o `apply`, o nome).

### random

- O `Math.random` traz um número "sempre maior que zero, é sempre menor que [1]". "Se eu quiser um número de 0 a 3 [...] você multiplica [...] por três"; com `Math.floor`, 0 a 2; com `Math.ceil`, 1 a 3.

```javascript
Math.ceil(10.2);                       // 11
Math.floor(10.9);                      // 10
Math.round(10.5);                      // 11
Math.cbrt(27);                         // 3
var numbers = [1, 2, 3, 4, 8, -10];
Math.max.apply(Math, numbers);         // 8 (hoje: Math.max(...numbers))
Math.floor(Math.random() * 3);         // 0, 1 ou 2
```

### Fecho do curso

- "O desafio da semana 31, então, está lançado [...] Vai ser baseado no nosso desafio final."
- "Na semana que vem vai continuar vendo [...] sobre módulos, sobre testes [...] a gente vai ter ainda mais umas duas ou três aulas."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência específica de `Math`; precisões `[external]` pela especificação ECMAScript e pela MDN, de memória, sem fetch. Verificado no Node 22: `Math.ceil(10.2)` 11, `Math.ceil(10.0)` 10, `Math.floor(10.9)` 10, `Math.round(10.5)` 11, `Math.round(10.4999)` 10, `Math.round(-10.5)` -10, `Math.sqrt(9)` 3, `Math.cbrt(12)` 2,289, `Math.cbrt(27)` 3, `Math.max(1,2,3,4,8,-10)` 8, `Math.min(...)` -10, `Math.max()` -Infinity, `Math.min()` Infinity, `Math.max(1, 'a')` NaN, `Math.max.apply(Math, [1,8,-10])` 8.

1. **"Um objeto que você instancia" está errado.** `Math` não é construtor: `new Math()` lança `TypeError`. A aula acerta logo depois ("não é uma função").
2. **`Math.random()` pode dar 0.** O intervalo é [0, 1): inclui 0, exclui 1. Logo `Math.ceil(Math.random() * 3)` dá 0 quando `random()` devolve exatamente 0 (raro, mas possível); para 1 a 3, o padrão é `Math.floor(Math.random() * 3) + 1`. Não é criptograficamente seguro: para token ou senha, `crypto.getRandomValues` `[external]`.
3. **`Math.round` com negativos não segue a regra escolar.** O ,5 vai sempre para +∞: `Math.round(-10.5)` é -10, não -11.
4. **"`floor(10.9)` deveria arredondar pra 11"** na fala quer dizer "pelo arredondamento normal"; o `floor` dá 10.
5. **Sem argumentos**, `max` dá -Infinity e `min` dá Infinity; qualquer argumento não numérico dá NaN. O "Wendel" e o "anel" da legenda podem ser Infinity e NaN (confiança baixa).
6. **Hoje: spread.** Desde o ES2015, `Math.max(...numbers)`. Com arrays enormes (centenas de milhares de itens), tanto `apply` quanto spread estouram o limite de argumentos; aí, um `reduce`.
7. **`cbrt`, `sign`, `trunc`, `hypot`, `log10`** e outros vieram no ES2015; o curso é ES5, mas usa `cbrt` porque o navegador já tinha.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/objeto-math-javascript]]
- [[wiki/concepts/call-e-apply-javascript]]
- [[wiki/concepts/objetos-javascript]]

## Open Questions

- **"o objeto [Math], que é o objeto... o objeto, e objeto"**: a legenda perdeu "Math"; inserido uma vez.
- **"eu vou mostrar que só gente pode"**: literal.
- **"Que é mais difícil, mas funciona"**: provavelmente o nome `Math.ceil`; literal.
- **"o 10 ponto"** (dígito perdido), **"10 pontos de valor"**, **"pois significa fechar"** (floor = chão?), **"vai redundar no chão"**: literais.
- **"`Math.sqrt`, ou SQL"**, **"o valor típico"**, **"Fonte da CB, cúbica. 8 pontos CB"**, **"32 pontos 28 vezes 2 28 vezes 12 pontos 28 deputados"**, **"a mesma fonte de Série C"**, **"o método ponto"**: literais.
- **"cabeça deixando rolando ali, mas na verdade era para ficar. Quando Wendel não mostrou, ele mostrou anel, pegar fogo"**: talvez `Math.max()` → -Infinity e NaN; literal.
- **"não vou dizer ao array"**, **"porque uma aceita"**, **"que vc diz do método que você faça"**: literais.
- **"Como mora fora entre 0 e 1"**: o `Math.random`; literal.
- **"abrir mais um ano de atividade e comenta no teu post Record"**: provavelmente "abre uma issue" no repositório do curso; literal.

## Raw quotes

- "Ele é um objeto mesmo, não é uma função."
- "A gente vai ter ainda mais umas duas ou três aulas."
