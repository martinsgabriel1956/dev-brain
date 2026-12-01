---
type: source
title: "Regex, parte 3 (JavaScript Ninja, semana 17, vídeo 03)"
aliases: ["JavaScript Ninja Regex parte 3", "JS Ninja replace com regex", "03 - Regex - Parte 3"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, replace, grupo-de-captura, unicode, ascii, escape, callback, arguments, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-regex-parte-3.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Regex, parte 3 (JavaScript Ninja, semana 17, vídeo 03)

## TL;DR

Terceiro e último vídeo da semana 17 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 16,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-regex-parte-2]]. Duas partes: a tabela Unicode por trás dos intervalos, e `replace` com regex.

- **Intervalos e a tabela:** `[a-g]` é o mesmo que `[abcdefg]`. `[A-z]` pega também `[ \ ] ^ _` e a crase; o certo é `[A-Za-z]`. `[0-9]` equivale a `\d` ([[wiki/concepts/classe-de-caracteres-regex]], [[wiki/concepts/unicode]]).
- **Escape:** o traço do texto era outro caractere (copiado e colado, mais comprido que o do teclado). "Sempre que você tiver em dúvida de algum caractere, você pode escapar dele."
- **`replace` com string troca só o primeiro;** com regex também, a menos que tenha `g` ([[wiki/concepts/metodos-de-string-javascript]]).
- **[[wiki/concepts/grupo-de-captura-regex|Grupos de captura]]:** parênteses capturam; `$1`, `$2` usam a captura na substituição; `$&` é o match inteiro.
- **`'$1'.toUpperCase()` não funciona,** porque `$1` "não é uma variável". A saída é passar uma **função** como segundo argumento: ela recebe o match, as capturas e mais itens (mostrados com `console.log(arguments)`), e o retorno vira a substituição.
- **Sem loop:** `/(\w)(\w)/g` com uma função que põe a primeira letra em maiúscula e a segunda em minúscula intercala as letras de "Fernando".
- Fecha a semana com o desafio 17.

## Key Claims

### Tabela Unicode e intervalos

- "A primeira página é essa, que é a sequência de caracteres da tabela Unicode."
- Com `[abcdefg]` "ele fez 211 matches"; com o intervalo, "os 211 matches do mesmo jeito". "No meio tem o b, c, d, e, f".
- `[a-z]` minúsculas, `[A-Z]` maiúsculas, as duas juntas para "tanto maiúsculas e minúsculas".
- Por que não `A-z`: "você vai estar pegando caracteres que você não quer". Entre o Z maiúsculo e o a minúsculo estão "o abre colchetes, a barra invertida, o fecha com[chetes], o sinal de circunflexo, underline e a crase".
- "Você tem que utilizar a maiúscula até o Z maiúsculo, [a] minúscula até z minúsculo."
- `[0-9]` "você pode substituir por barra d, que é a mesma coisa": 608 matches nos dois.

### \w e escape

- `\w` pega "todos os caracteres alfanuméricos citados". Ficou de fora um traço no fim do texto.
- O traço dentro da classe "vai representar" o intervalo; "então eu preciso escapá-lo". E o traço do texto "não é o mesmo traço que eu tenho no meu teclado": "são dois traços", e "o tamanho deles muda".
- "Não tem problema nenhum escapar, a não ser algumas letras que têm algum escape especial."

### replace

- `.replace('d', 'D')` "substitui somente o primeiro". Com `/d/` "ele vai fazer a mesma coisa": a regex, "por padrão", casa "um único resultado". Com a flag global, "mudei completamente o comportamento do replace".

### Grupos de captura

- Parênteses já agrupavam; "no caso do replace", agrupar com parênteses é criar "um grupo de captura".
- "$1 é um caractere especial que significa que eu estou pegando a primeira captura". `$1$1` dobra a captura ("d de D"); `$2` é a segunda.
- "O cifrão e comercial [...] pega [...] todas as capturas que ele tiver."

### replace com função

- "Isso aqui é um caractere especial, não é uma string [...] não é uma variável", então `toUpperCase` no `'$1'` não age.
- "O replace, quando utilizado com regex, você consegue utilizar uma função aqui."
- `console.log(arguments)`: "o primeiro parâmetro" é "o match inteiro"; o segundo, a primeira captura ("referente ao primeiro parênteses"); "o terceiro parâmetro é a segunda captura" ([[wiki/concepts/arguments-javascript]]).
- Sem `return`, a função devolve `undefined` e "ele substituiu tudo" por isso. Com `return` da primeira captura em maiúscula concatenada com a segunda, sai o D maiúsculo.
- `'Fernando'.replace(/\w/g, function(total, letra) {...})` põe tudo em maiúscula. Com `/(\w)(\w)/g` e duas capturas, a primeira em maiúscula e a segunda em minúscula intercalam: o "esquema [...] utilizando o loop" do desafio anterior, agora "sem precisar" do loop ([[wiki/concepts/callback-javascript]]).

### Fecho

- O desafio da semana 17 "já estava lançado". "Na próxima aula, vai ver um pouco mais sobre a regex."

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Transformação/Replace, Escape). Comportamento em JS da MDN, marcado `[external]`. Demos reproduzidas no Node 22.23.

1. **A demo do `[A-z]` acerta.** É a armadilha registrada a partir de [[wiki/sources/javascript-ninja-regex-parte-2]] (`/[A-z]/` casa `_` e `^`). A "tabela Unicode" mostrada é o bloco ASCII: os 128 primeiros code points do Unicode são os do [[wiki/concepts/ascii|ASCII]], então a ordem dos intervalos é a mesma ([[wiki/concepts/unicode]]).
2. **"Escapar qualquer caractere" depende da flag `u`.** `[external]` Sem `u`, `\a` e `\@` viram a própria letra (verificado: `/\a/.test('a')` dá `true`), e escapar letra é arriscado (`\d`, `\w`, `\b` têm sentido). Com `u`, escape desnecessário é erro: `new RegExp('\\a', 'u')` e `new RegExp('\\-', 'u')` lançam `SyntaxError` ("Invalid escape"); `[\-]` com `u` vale. Regra segura: escape só os caracteres de sintaxe (`. * + ? ^ $ { } ( ) | [ ] \ /` e o `-` dentro de classe).
3. **O traço "esquisito" era outro code point.** `[external]` O provável é o meia-risca `–` (U+2013), que a Wikipédia usa entre números; o do teclado é `-` (U+002D). Verificado: `'1–2'.match(/[\w-]/g)` dá `['1', '2']` e `/[\w–]/g` dá `['1', '–', '2']`. Escapar não muda nada aqui: o que resolve é pôr o caractere certo na classe ou usar `–` ([[wiki/concepts/unicode]]).
4. **`$1` não é variável: é padrão de substituição.** `[external]` `'$1'.toUpperCase()` é `'$1'`, então o resultado sai inalterado (verificado: `'Conde'.replace(/(d)/g, '$1'.toUpperCase())` dá `'Conde'`). Outros padrões: `$&` (match inteiro), `` $` `` e `$'` (antes e depois), `$<nome>` (grupo nomeado), `$$` (cifrão literal). `$&` é o match inteiro, não "as duas capturas juntas": com `/(d)(e)/` coincidem porque os grupos cobrem o match todo ([[wiki/concepts/grupo-de-captura-regex]]).
5. **Argumentos da função de substituição.** `[external]` Verificado com `'Conde de'.replace(/(d)(e)/g, function () { console.log(arguments) })`: `['de', 'd', 'e', 3, 'Conde de']`, ou seja, match, captura 1, captura 2, **posição** e **string inteira** (mais o objeto `groups` se houver grupos nomeados). A função é chamada uma vez por match; a "756 vezes, 156 itens" da tela não dá para reconstruir.
6. **Retorno da função.** `[external]` Sem `return`, cada match vira `'undefined'` (string), o "ele substituiu tudo" da aula. O retorno é convertido para string.
7. **Letras intercaladas e tamanho ímpar.** `[external]` `'fernando'.replace(/(\w)(\w)/g, (m, a, b) => a.toUpperCase() + b.toLowerCase())` dá `'FeRnAnDo'`. Com tamanho ímpar a última letra fica sem par e não é tocada: `'abc'` vira `'Abc'`. Alternativa: `/\w/g` com o índice do match (quarto argumento) ou `/(\w)(\w)?/g`.
8. **`replaceAll`.** `[external]` Desde o ES2021, `replaceAll('d', 'D')` troca todos sem regex; com regex, exige `g` (sem `g` lança `TypeError`, verificado) ([[wiki/concepts/metodos-de-string-javascript]]).
9. **Arrow function hoje.** `[external]` O `arguments` da demo só existe em `function`; numa arrow, use parâmetros nomeados ou rest (`(...args)`) ([[wiki/concepts/arguments-javascript]]).
10. **Legenda.** Trocas principais: "da Silva que"→Daciuk, e; "metro no Met"→método match; "tabela única"→tabela Unicode; "mortes"/"metros"/"mete"→matches; "usei"→z; "onde"→underline; "explicar Paulo"→escapá-lo; "replay"→replace; "RGS"/"Resex"/"registar"/"região"/"sexo"/"reflexo"→regex; "esfinge"/"estilingue"→string; "US$ 1"→$1; "parentes"→parênteses; "fantoche"/"fantochada"→função; "conselho apontou argumentos"→console.log, arguments; "Rei"→array; "México"/"Met"→match; "Lupi"→loop. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/wikipedia]]: o texto de teste, de onde vem o traço "esquisito".

## Concepts

- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/grupo-de-captura-regex]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/unicode]]
- [[wiki/concepts/ascii]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/callback-javascript]]

## Open Questions

- **"Para quem quer acertar"**, **"a tabela de coisas pra, está"**, **"está apaixonada"**: literais.
- **"Até já era de até hoje"**, **"entre o ar e o jeito"**, **"a letra sim z"**: o intervalo `[a-g]` e `[a-z]` ditados; literais.
- **"Esse intervalo de Amarildo fazer maiúscula [...] lá maiúsculo até os minutos com o"**, **"onde o Amarildo está"**: provavelmente "A maiúsculo"; literais.
- **"Sei te olhar"**, **"apegado a minúsculo"**, **"que dou a maiúscula"**, **"Estado"**: literais.
- **"608 matches e 09"**: literal.
- **"Vai casar com a escola. Olha só com quem andas"**: talvez "com o underscore", que `\w` inclui; **"o quarto homem"**: o traço que ficou de fora; literais.
- **"Aquele beijo de caracteres, do até os dedos era até o 9"**: o intervalo `0-9`; literal.
- **"Referentes ao tamanho da Ideli que teve que muda dando conta do outro tipo"**, **"quando a escória é esse traço esquisito"**: literais.
- **"Se Injection está no primeiro parâmetro"**: provavelmente "se em vez de string"; **"como ele comete"**, **"ele substitui tamanho"**: literais.
- **"Vão colocar um pedacinho pra cima dele"**, **"todos os itens que ele achar dessa rede"**: literais.
- **"O Tracy Tracy D"**, **"o DN Malta"**, **"pelo TD"**, **"td por pra sem gracinha"**, **"tras sem entrar sem ler"**, **"o dia inteiro"**: a demo de `$1$1`, `$2$1` e `$&`; literais.
- **"Botar um show"**, **"transformando em apoio"**, **"letra ponto quê"**, **"a letra vai ser apoio"**, **"ponto que logo"**, **"vou dar um show"**: provavelmente `toUpperCase`/`toLowerCase`; literais.
- **"Nem sei, Rei"**, **"por defeito"**, **"captura total, d, dado qualquer, invariáveis"**, **"segundo o capítulo"**, **"uma concatenar mudei"**: literais.
- **"Minha fala, Michel"**, **"a câmera captura"**, **"por 12 letras"**, **"sem precisar utilizar estado"**: literais.
- **"Meu nome invertido"**: a demo intercala maiúsculas e minúsculas, não inverte a ordem.
- **"Queria uma ficha no vídeo Bambi comentar pouco não reconhece mesmo"**: provavelmente "crie uma issue no repositório"; literal.

## Raw quotes

- "se você fizer isso você vai estar pegando caracteres que você não quer"
- "$1 é um caractere especial que significa que eu estou pegando a primeira captura"
- "o replace, quando utilizado com regex, você consegue utilizar uma função aqui"
