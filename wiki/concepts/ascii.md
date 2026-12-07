---
type: concept
title: "ASCII"
aliases: ["ascii", "american standard code for information interchange", "tabela ascii"]
date_created: 2026-06-10
date_updated: 2026-12-07
source_count: 8
tags: [ascii, charset, encoding, strings, cs-fundamentals, representacao, decode, iso-8859-1]
skill: cs-fundamentals
status: stable
---

# ASCII

ASCII (American Standard Code for Information Interchange) é o [[charset]] mais antigo e mais difundido. Define 128 caracteres (valores 0–127) usando 7 bits — e é simultaneamente charset e encoding porque 1 byte é suficiente para representar qualquer caractere.

## Estrutura

| Faixa | Conteúdo |
|---|---|
| 0–31 | Caracteres de controle (newline, tab, null…) |
| 32–126 | Caracteres imprimíveis (letras, dígitos, pontuação) |
| 127 | DEL (delete) |

Exemplos de mapeamento:

| Decimal | Binário | Caractere |
|---|---|---|
| 72 | 01001000 | H |
| 101 | 01100101 | e |
| 65 | 01000001 | A |
| 48 | 00110000 | 0 |

## Por Que ASCII é Charset e Encoding ao Mesmo Tempo

Nos computadores modernos a menor unidade endereçável de memória é 1 byte (8 bits). Como ASCII usa no máximo 7 bits (128 valores), 1 byte é sempre suficiente — sem ambiguidade de leitura. Basta pegar o byte e consultar a tabela.

## Limitação: 128 Caracteres Não São Suficientes

ASCII não suporta:
- Acentos (á, é, ç, ñ…)
- Emojis
- Qualquer idioma não baseado no alfabeto latino inglês (árabe, chinês, japonês, grego…)

Essa limitação gerou demanda por codificações mais abrangentes — primeiro extensões regionais de 8 bits como [[iso-8859-1-latin-1]] (dobra o espaço para 0–255, já com acentos), e depois pelo [[unicode]] e pelo [[utf-8]] como solução universal.

## Contraste com Huffman Coding: Largura Fixa vs. Variável

[[wiki/sources/gzip-deflate-huffman-lz77]] usa o ASCII de 7 bits fixos como contraste didático para explicar por que o Huffman coding — algoritmo por trás do deflate/gzip, ver [[wiki/concepts/compactacao-de-texto]] — comprime texto: em ASCII, **todo** caractere gasta exatamente 7 bits, independente de quão frequente ou raro ele seja. Na árvore de Huffman, cada caractere tem um comprimento de código **variável**, proporcional à sua frequência no texto (caracteres comuns ficam mais rasos na árvore = menos bits; caracteres raros ficam mais fundos = mais bits). É essa troca de largura fixa por largura variável — não qualquer mágica sobre os bytes em si — que gera a compressão.

## O "Bit de Verificação" do 8º Bit

[[wiki/sources/codificacao-de-caracteres-ascii-iso-8859-1-unicode]] descreve o ASCII como usando 1 byte (8 bits) por símbolo, mas apenas 7 bits de dado — o 8º bit tratado como bit de verificação. Isso é reflexo da origem histórica do ASCII em transmissão serial (paridade); em contextos modernos como um decoder [[utf-8]], esse mesmo bit tem outro papel: sempre `0` num byte ASCII válido, ele é o que permite ao decoder distinguir ASCII de bytes de continuação multi-byte (ver seção abaixo). Framings complementares, não contraditórios.

## Compatibilidade com UTF-8

O [[utf-8]] foi projetado para ser 100% retrocompatível com ASCII: qualquer byte com valor 0–127 em UTF-8 representa exatamente o mesmo caractere que em ASCII. Código ASCII válido é automaticamente UTF-8 válido.

## O Fast Path do ASCII num Decoder UTF-8

Como todo byte ASCII tem o bit mais significativo em `0` (`b0 < 0x80`), um decoder [[utf-8]] pode identificar caracteres ASCII com uma única comparação, sem precisar de nenhuma operação bitwise — o byte já É a runa completa. [[wiki/sources/algoritmo-decode-utf8-com-tdd]] usa exatamente esse atalho como primeiro `case` do algoritmo, antes de entrar na lógica mais complexa de [[bitwise-operations|AND/OR/shift]] para caracteres multi-byte.

## Maiúscula vs. Minúscula: Uma Diferença de Exatamente 32

[[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]] destaca um detalhe da tabela que as outras fontes não nomeavam explicitamente: toda letra minúscula fica **32 posições depois** da maiúscula correspondente (`'A'=65, 'a'=97`; `'B'=66, 'b'=98`...). Na prática, isso significa que alternar a caixa de uma letra é, em binário, **ligar ou desligar um único bit** — o bit de valor 32 no padrão de 8 bits do caractere. É o mesmo tipo de atalho bit a bit que o [[bitwise-operations|fast path de decodificação]] explora, só que aplicado a mudança de caixa em vez de detecção de largura.

## Demonstração Física: Soletrando com Voluntários

A mesma fonte descreve um exercício em sala onde 8 voluntários representam, com as mãos levantadas ou abaixadas, os 8 bits de um byte (pesos 1, 2, 4, 8, 16, 32, 64, 128) — cada rodada de "levantar ou não a mão" corresponde a um byte, e a plateia decodifica o valor decimal resultante consultando a tabela ASCII. Três rodadas decodificam os valores 66, 79 e 87 — B, O, W — soletrando "BOW". Serve como demonstração tangível de que uma mensagem de texto é, literalmente, uma sequência de decisões binárias por posição.

## No JavaScript Ninja, semana 17, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-2]], intervalos de regex como `[A-Z]` e `[a-z]` seguem a ordem da tabela. `[external]` Por isso `[A-z]` é armadilha: entre `Z` (90) e `a` (97) estão `[`, `\`, `]`, `^`, `_` e `` ` ``, e `/[A-z]/` casa `_` e `^` (verificado no Node 22) ([[wiki/concepts/classe-de-caracteres-regex]]).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], a aula mostra na tabela os caracteres entre `Z` e `a` ("abre colchetes, a barra invertida, o fecha com[chetes], o sinal de circunflexo, underline e a crase") para explicar por que `[A-z]` não serve ([[wiki/concepts/classe-de-caracteres-regex]]).

## Key Sources

- [[wiki/sources/como-strings-realmente-funcionam]]
- [[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]] — relação exata de 32 entre maiúscula e minúscula; demonstração física com voluntários soletrando "BOW"; exercício de decode de 3 bytes (72, 73, 33 → "HI!")
- [[wiki/sources/algoritmo-decode-utf8-com-tdd]] — ASCII como caso trivial (fast path) no decoder
- [[wiki/sources/codificacao-de-caracteres-ascii-iso-8859-1-unicode]] — estrutura de bits (7 dados + verificação), tabela de contiguidade alfabética, exercício de decode
- [[wiki/sources/gzip-deflate-huffman-lz77]] — ASCII (largura fixa) como contraste didático para explicar o Huffman coding (largura variável)
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: [A-z] pega os seis símbolos entre Z e a
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: os seis entre Z e a, mostrados na tabela

## Na aula de hardware do CS50 Understanding Technology

Com a tabela do asciichart.com, Malan mostra que o mesmo padrão de bits é número ou letra conforme o programa que o lê: para o Word ou o Google Docs, 65 é A; para uma calculadora, é 65. Exemplo final: os bytes 72 e 73 formam "HI". Ele diz que o ASCII usava 7 bits, ou 8 no "ASCII estendido", que na prática não é um padrão único, e sim várias code pages. ([[wiki/sources/cs50-understanding-technology-hardware]])

## Key sources (adição 2026-12-07)

- [[wiki/sources/cs50-understanding-technology-hardware]]: contexto decide número × letra; 72 73 = HI
