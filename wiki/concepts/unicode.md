---
type: concept
title: "Unicode"
aliases: ["unicode", "codepoint", "unicode charset", "universal character set"]
date_created: 2026-06-10
date_updated: 2026-12-07
source_count: 13
tags: [unicode, charset, utf-8, strings, cs-fundamentals, internacionalização, surrogate-pair, codepoint-maximo, iso-8859-1]
skill: cs-fundamentals
status: stable
---

# Unicode

Unicode é um **[[charset]]** universal: define um espaço de mais de 1,1 milhão de codepoints (U+0000 a U+10FFFF), cobrindo todos os idiomas escritos conhecidos, símbolos matemáticos, emojis e caracteres históricos.

**Unicode não é um encoding.** Ele apenas diz qual valor numérico corresponde a qual caractere — não como armazenar esse valor em bytes.

## Charset, Não Encoding

Essa distinção é crítica:

| | O que diz |
|---|---|
| **Unicode (charset)** | U+4E16 = 世, U+1F600 = 😀, U+0048 = H |
| **UTF-8 (encoding)** | Como armazenar U+4E16 em bytes (3 bytes: `E4 B8 96`) |
| **UTF-16 (encoding)** | Como armazenar U+4E16 em bytes (2 bytes: `4E 16`) |
| **UTF-32 (encoding)** | Como armazenar qualquer codepoint em 4 bytes fixos |

O mesmo charset Unicode pode ser serializado com encodings diferentes.

## Compatibilidade com ASCII

Os primeiros 128 codepoints do Unicode (U+0000–U+007F) são idênticos ao [[ascii]]. Isso não é coincidência — foi uma decisão de design para garantir retrocompatibilidade.

## Por Que Veio Depois do ASCII

O [[ascii]] suporta apenas 128 caracteres — suficiente para inglês, insuficiente para o resto do mundo. Antes do Unicode, a solução paliativa foram charsets regionais de 8 bits como [[iso-8859-1-latin-1]] (Brasil e Europa Ocidental), cada um cobrindo só um grupo de idiomas e incompatível com os demais (Shift-JIS, GB2312…). Unicode foi criado para ser o mapeamento único e definitivo de todos os caracteres de todos os idiomas, eliminando essa proliferação.

## Imprecisão Terminológica Comum: Chamar Unicode de "Codificação"

[[wiki/sources/codificacao-de-caracteres-ascii-iso-8859-1-unicode]] descreve Unicode como uma "codificação" que "usa de 8 a 32 bits", tratando-o no mesmo nível que UTF-8. Didaticamente razoável, mas tecnicamente impreciso: Unicode é o *charset* (o espaço de codepoints); quem varia de 1 a 4 bytes é o *encoding* (UTF-8, UTF-16, UTF-32) que o serializa. Ver distinção completa em [[charset]].

## Limites: Codepoint Máximo e Faixa Reservada para Surrogates

O espaço de codepoints do Unicode não é infinito nem uniformemente utilizável:

- **Codepoint máximo**: `U+10FFFF`. Nenhum codepoint válido existe acima desse valor — um decoder [[utf-8]] correto precisa rejeitar qualquer runa decodificada além desse limite.
- **Faixa de surrogate pairs**: `U+D800`–`U+DFFF` é reservada para representar pares substitutos em UTF-16 (onde codepoints acima de `U+FFFF` precisam de 2 unidades de 16 bits). Essa faixa **nunca** deve aparecer como resultado de uma decodificação UTF-8 válida — é tratada como erro, não como um caractere legítimo.

[[wiki/sources/algoritmo-decode-utf8-com-tdd]] implementa ambas as checagens explicitamente num decoder UTF-8 em Go; o bug do codepoint máximo foi, segundo o autor, o mais difícil de diagnosticar em toda a implementação.

## Relação com UTF-8

O encoding dominante para Unicode é o [[utf-8]], criado por Ken Thompson e Rob Pike. UTF-8 usa largura variável (1–4 bytes por codepoint), mantém compatibilidade total com ASCII e é o encoding padrão na web e na maioria das linguagens modernas.

## Relação com Outros Conceitos

- [[charset]] — Unicode é o maior e mais abrangente charset existente
- [[ascii]] — subconjunto de Unicode (U+0000–U+007F)
- [[iso-8859-1-latin-1]] — charset regional predecessor, substituído pelo Unicode como solução universal
- [[utf-8]] — o encoding mais usado para Unicode
- [[string]] — toda string moderna é Unicode + UTF-8 por padrão

## Emoji é Caractere, Não Imagem

[[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]] usa emoji como exemplo canônico e visual da distinção charset/encoding: um emoji não é uma figura — é um **caractere** cujo padrão de bits (ex.: 32 bits, valor decimal ~4.036.991.106 para "rosto chorando de rir") é padronizado globalmente pelo Unicode Consortium. A **aparência gráfica** específica (o desenho exibido) é decidida individualmente por cada fabricante (Apple, Google, Microsoft, Telegram) — o que explica por que o "mesmo" emoji parece (ou se anima) diferente dependendo da plataforma, mesmo representando exatamente o mesmo codepoint por baixo. Um teclado de emoji é, tecnicamente, um teclado de fontes diferentes e mais coloridas/gráficas.

## Unicode em identificadores JavaScript (JavaScript Ninja)

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], "o JavaScript [...] [é escrito] com um conjunto de caracteres Unicode", e identificadores aceitam `π`. A regra exata é a das propriedades *ID_Start*/*ID_Continue*: letras de qualquer alfabeto valem, emoji não ([[wiki/concepts/identificadores-javascript]]).

## No JavaScript Ninja, semana 17, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-1]], a flag `i` ignora caixa. [skill: cs-fundamentals] Para texto fora do ASCII, `\w` não cobre letras acentuadas nem com a flag `u`; use `\p{L}` com `u` ([[wiki/concepts/regex-expressao-regular]]).

## No JavaScript Ninja, semana 17, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-2]], o intervalo `[a-z]` de uma regex "vem" da "tabela Unicode", tema anunciado para o vídeo seguinte. `[external]` O intervalo é por code point, então `[a-z]` não pega `é`, e `\w` também não; `\p{L}` com `u` pega (verificado no Node 22) ([[wiki/concepts/classe-de-caracteres-regex]]).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], a "tabela Unicode" mostrada é a primeira página, o bloco que coincide com o [[wiki/concepts/ascii|ASCII]]; dela vem a ordem dos intervalos de regex. Um traço copiado da Wikipédia não casa com o do teclado: "são dois traços". `[external]` Provavelmente o meia-risca U+2013 contra o hífen U+002D; `'1–2'.match(/[\w-]/g)` dá `['1', '2']` (verificado no Node 22).

## No JavaScript Ninja, semana 18, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-continuacao-de-regex]], `\s` é apresentado como espaço, tabulação e quebra de linha. `[external]` Em JS, `\s` segue o Unicode: inclui NBSP (U+00A0), U+2028/U+2029, U+FEFF e a categoria Zs, mas não U+200B (*zero width space*); verificado no Node 22. Texto copiado da web costuma trazer NBSP, que `/ /` não casa.

## No JavaScript Ninja, semana 18, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-negacao]], `[^aeiou]` nega as vogais. `[external]` Sem `i` e sem as acentuadas, `'Água é'.match(/[^aeiou]/g)` dá `['Á', 'g', ' ', 'é']`; e `\W` conta `é` como não alfanumérico. Saídas: listar as acentuadas, `normalize('NFD')` antes, ou `\p{L}` com `u` (verificado no Node 22).

## Key Sources

- [[wiki/sources/como-strings-realmente-funcionam]]
- [[wiki/sources/algoritmo-decode-utf8-com-tdd]] — validação de codepoint máximo (`U+10FFFF`) e rejeição de surrogate pairs num decoder real
- [[wiki/sources/codificacao-de-caracteres-ascii-iso-8859-1-unicode]] — framing didático de Unicode como "codificação" de 8–32 bits (imprecisão frente à distinção charset/encoding)
- [[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]] — emoji como caractere padronizado (não imagem); exemplo visual de divergência de renderização entre iOS/Google/Telegram para o mesmo codepoint
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: π como nome de variável
- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: flag i; \p{L} com u para letras acentuadas
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: intervalos de regex pela tabela Unicode
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: tabela Unicode; meia-risca × hífen
- [[wiki/sources/javascript-ninja-continuacao-de-regex]]: JavaScript Ninja, semana 18, vídeo 01: \s inclui espaços Unicode (NBSP)
- [[wiki/sources/javascript-ninja-regex-negacao]]: JavaScript Ninja, semana 18, vídeo 02: [^aeiou] e \W com acentuadas

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], `length` "conta a quantidade de caracteres". `[external]` Em JavaScript conta unidades de código UTF-16: `'😀'.length` é 2 e `[...'😀'].length` é 1 (verificado no Node 22). `charAt` e colchetes também indexam por unidade, e podem partir um emoji ao meio ([[wiki/concepts/metodos-de-string-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 05 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string-parte-2]], `toUpperCase`/`toLowerCase` para caixa alta e baixa. `[external]` A conversão depende do idioma: `'ß'.toUpperCase()` dá `'SS'` e `'i'.toLocaleUpperCase('tr')` dá `'İ'` (verificado no Node 22); para texto de usuário, `toLocaleUpperCase` ([[wiki/concepts/metodos-de-string-javascript]]).

## Na aula de hardware do CS50 Understanding Technology

Malan apresenta o Unicode como superconjunto do ASCII que cobre línguas asiáticas e emoji, "padronizando" qual padrão de bits é uma carinha feliz. O "superconjunto" vale para o charset (os 128 primeiros codepoints são o ASCII), não para o encoding. ([[wiki/sources/cs50-understanding-technology-hardware]])

## Key sources (adição 2026-12-07)

- [[wiki/sources/cs50-understanding-technology-hardware]]: Unicode como superconjunto do ASCII, para leigos
