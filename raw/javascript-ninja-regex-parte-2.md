# Regex, parte 2

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e nós estamos falando sobre expressões regulares.

Bom, a gente viu que a gente tem o tipo primitivo de expressões regulares, que são representados por duas barras, que tem o objeto para a gente vai ver daqui a pouquinho. A gente viu que expressões regulares pode utilizar literais, que caracteres alfanuméricos, ou seja, a letra, a letra maiúscula, minúscula e número, são caracteres alfanuméricos, letras e números. Basicamente são caracteres literais em expressões regulares. A gente tinha também duas flags, que são as flags [g e] i, que são global, ignore case.

## Barra w e barra d

E agora [a] gente vai ver alguns termos, que são esses termos [que a] gente tá vendo aqui: que o barra w representa caracteres alfanuméricos, e Wanderley, onde, no caso, é o barra d representa números, ou seja, dígitos, né.

Então o que acontece? A gente estava vendo aqui no texto, que tem um texto específico, certo? E a gente tá casando utilizando match. Isso está casando aqui alguns termos. Só que assim: eu tenho esse texto e eu vou casar. Ele tem ASP.NET com uma expressão regular, por exemplo, pra pegar os amigos maiúsculo global, seja o cara, todos os demais. Ele tem dois M minúsculos. Como isso aqui não me diz nada?

Uma forma de utilizar expressões regulares para casar qualquer tipo de caractere. Por exemplo, quero casar todas as letras. Eu quero que ele me traga para mim tudo que foi letra. Tudo que foi feito não quero que ele traga pra mim. Como eu faço isso? Eu utilizo o barra w. Usar aqui só uma vez, no barra. Ele vai trazer a primeira letra que ele encontrou. Se eu utilizar o barra w como global, com a flag global, ele traz para mim um array aqui com 608 itens, que são o quê? Todas as letras separadas. Olha só que bacana e legal. Então é isso que acontece.

Ele educado, como eu falei, de pessoas singulares: cada um com apenas um único caractere no texto, ou expressões regulares vão casar com apenas um único caractere. Por isso ele me traz um array gigantesco. Como o que eu faço para cada palavra? Então eu quero casar, eu quero casar palavras. Como eu faço para casar palavras?

## Números e o retorno null

Vamo dá o exemplo dos números. Eu quero casar aqui esses números, quero casar o 1835 aqui. Lá, vou fazer meu texto.match(1935). Também isso passa aqui entre barras, que é uma expressão regular de regex: texto.match(/1885/). Ele trouxe para mim 1885, mas isso aqui não tem nada a ver. Ele está colocando um número em torno daquele mesmo muro que está roubando, ou está colocando alguma coisa certo ou não aquilo.

Então, por exemplo, se ele tiver um penso que não caso aqui, que acontece? Se eu tiver um texto que não casa, ele vai retornar null. Eu não dei a palavra Fernando e fui seguido em seguida. Eu não dei a palavra Fernando no meu texto, logo ele vai retornar para a gente. No entanto, sempre que o match não conseguir, sempre que o regex que você colocar aqui não consiga fazer um match, o número, seja por palavras ou por letras, ele vai retornar null. Bom.

Então a gente viu que o w, ele vai casar com qualquer caractere alfanumérico. No caso, é o d, o barra d, ele vai casar com dígitos. Então, como eu faço para casar como diz o meu texto? Se eu fizer aqui texto.match(/\d/), ele vai trazer o primeiro número pessoalmente que ele encontrar. Foi o número 1, certo? Ou seja, o número 1 aqui de 13 de junho. Se eu colocar o g, ele vai trazer globalmente todos os números. Então todos os números que ele encontrou, ele vai trazer: um, aí vai trazer o trem. Está basicamente isso.

E se eu quiser casar dois números, por exemplo? Vou fazer aqui texto.match. Como eu faço para casar dois números? Barra d barra d. Ele vai fazer: sempre que tiver dois números, ele vai trazer pra mim. Nesse caso eu mandei ele trazer uma única vez dois números, um número seguido de outro número. Então ele trouxe aqui pra mim o 13. Se eu fizer isso globalmente, ele vai trazer pra mim o 13 e 18 mil e 4 04. Está aí o 18 de novo aqui, é 18 mil 8 5 7 5, e por aí vai.

## Classes de caracteres ou listas

Então aquilo vai trazer classes de caracteres. Então, basicamente, a expressão regular você vai utilizar para fazer casar coisas. Nesse caso, estamos mostrando coisas bem simples, só pra você entender como são as coisas que casam e como funciona dentro do JavaScript. Isso a gente vai ver que tem algumas coisas mais legais que [a] gente pode utilizar, por exemplo, classes de caracteres ou listas. O que são essas classes de caracteres ou listas?

Basicamente, uma classe de caracteres é quando você quer casar com algum tipo de, algumas letras específicas. Eu vou mostrar aqui fora de JavaScript, porque não vai ter muito sentido mostrá-la, só para você visualizar como é que funciona.

Então, por exemplo, eu quero casar, eu quero pegar todas as letras desse texto. Então vou usar o global e vou usar a letra. Ele mostrou aqui pra mim todos usar você, que eu quero mostrar todos os usar e todos os, todos nós seguindo gere. Ele trouxe aqui. Eu quero mostrar todos os D. D. O D seguido D. Temer vai casar para mim todos os D aqui. E eu quero casar, eu quero casar todos os d em todos os. Só que eu não tenho o D seguido de dar fim. Que eu posso fazer?

Posso utilizar o, basicamente isso aqui é ou lógico. Quando você utiliza um pipe, que ele vai fazer, ele, ele vai trazer ou o D, ou o D. Ele vai procurar o D ou o d, a qualquer um desses que ele encontra, ele vai trazer. Se eu trouxer você não utilizam o box, vai trazer o D. Mas sim, vai ter aqui, por exemplo, B ou D, ele vai trazer do mesmo jeito. O primeiro, porque o primeiro B, é só isso que ele vai trazer. Ou seja, não importa a ordem: ele vai trazer ou esse, é o que ele achar primeiro, é globalmente falando. Ele vai buscar em todo texto pra mim. EI, EI, Estado.

As classes de caracteres são representadas por colchetes, que são os colchetes. Os colchetes [é] o que vai representar a classe de caracteres, no início, a classe de caracteres. Aqui dentro dos colchetes, eu começo a classificar uma classe. Uma classe é uma busca que eu estou fazendo por um único caractere. Só que eu posso colocar os caracteres aqui dentro para dizer: "sim, eu quero que ele busque ou por B, ou C, ou D". Basicamente ele vai fazer o ou pra mim, e qualquer um desses caracteres aqui casar aqui no texto, ele vai trazer.

Eu quero que traga um ou dois ou três. Então, basicamente, eu quero que ele traga que, sempre que tiver um, dois ou três mil, tem essa cara que entrega pra mim. É basicamente fazer um ou dois ou três. É a mesma coisa que fazer isso aqui: utilizar classes de caracteres aqui. E aqui dentro não precisa do ou. Então eu posso colocar os caracteres diretos, que não precisa ser uma sequência, do 1, 2, 3. Aqui eu posso utilizar dessa forma, contou utilizando uma, estou procurando uma lista, como se fosse um array. Só que eu não preciso separar por vírgula, não preciso colocar entre eles, porque a própria mídia sabe que isso aqui é uma expressão regular e eu quero que traga um desses caracteres aqui. Basicamente, é assim que funcionam as listas.

## Agrupamento de caracteres

Mas eu posso fazer também um agrupamento de caracteres. Basicamente, o que é o agrupamento de caracteres? Bom, agrupamento de caracteres: eu vou utilizar os meus parênteses para fazer um agrupamento. Como eu faço agrupamento de caracteres? Por exemplo, eu quero que traga pra mim, aquela que traga para mim, que vou fazer uma lista. No caso, que traga 1 2 3 7, por exemplo, 1 8 7 5, por exemplo. Quero que traga todos os 1, todos os 8 ou 17, todos os cinco estados, e quero que entrada 1 8 1 7 também, 1 8 1 7.

Olha só, vou repetir que os caracteres, mas eu quero que traga esses dois caras aqui pra mim. Como eu faço para agrupar eles? Quando eu preciso fazer um agrupamento, eu utilizo os parênteses. Então, basicamente, ele vai trazer para mim 8 7 5. Eu posso agrupar também 8 1 7. Então, basicamente, se quiser fazer trazer um grupo, tirar 8 e 17 horas, só que ele vai fazer tudo o que for 1 8 1 7 dentro do agrupamento aqui. Vou falar besteira, tá, aqui dentro do, dentro do grupo de caracteres. Ele tem que ser fora da lista: 8 7 5, 8 17 ou 8 17.

Isso aqui vai fazer um agrupamento de caracteres que, nesse caso, não possui entre parênteses. Eu podia colocar simplesmente isso aqui, porque ele vai ser esse número seguido desse número aqui. Ele vai casar com esse cara, que tá bom. Algo bastante simples assim, essa primeira parte de regex. Só que no próximo vídeo [a] gente vai ver algumas outras coisas mais legais, como utilizar de forma prática esse tipo de coisa.

## Sequências de caracteres com o traço

Geeks aqui, é basicamente essas boas coisas, quem te viu. Antes de finalizar, eu vou mostrar mais uma coisa pra vocês, que é a questão de você utilizar sequências de caracteres.

Então, por exemplo, digamos que você queira os caracteres de 1 a 9. Então você vai fazer o que você quer: todos os caracteres de 1 a 9. Você pode fazer dessa forma, que ele vai casar com qualquer caractere. 9. Se você fizesse sem a lista, só o que acontece? Ele vai procurar um caractere, o número 1, seguido do 2, seguido do 3, seguido do 4, tá? Então, assim, cada um desses vai casar com um caractere quando você usa a lista. A lista representa um único caractere. Então eu estou dizendo que quero casar um único caractere com qualquer um desses caras aqui dentro. É para isso que serve a lista. Isso significa que a lista representa um caractere. Essa, essa lista, no caso aqui, com essa classe de caracteres: a classe, ou a lista, ela representa um único caractere.

Eu quero trazer todos os dígitos de 1 a 9. Então posso fazer isso, ou dizer o 9, no caso, todos os números aqui, está. Eu posso fazer isso, eu posso utilizar o barra [d], que vai servir do mesmo jeito, vai trazer só dígitos para mim. Ou eu posso, ou pode utilizar também, posso utilizar o traço, que ele vai dizer para mim, ele vai me dar uma, digamos, uma sequência de caracteres. Então quero todos os caracteres de 0 a 9. Então todos os caracteres de 0 a 9, que inclui 1 8 7 5, todos os caracteres de 0 a 9.

Beleza. Se eu quiser pegar as letras: todos os caracteres de base. Olha só, que todos os caracteres minúsculos please. Ou, se eu quiser, use maiúsculas: todos os caracteres maiúsculas, de a maiúscula e maiúscula. Se eu quiser todos os caracteres maiúsculas, todos os minúsculos e todos os números: a maiúsculo. Assim, usei maiúsculo, minúsculo, assim, o z minúsculo, e 0 a 9. Assim eu pego todos os itens. Só não pegou espaço também. Ele pegou, não pegou o ponto, não pegou espaço, e entrou só os caracteres alfanuméricos. Daqui pra frente, não pegou traço.

Você vê que o traço aqui representa o próprio traço? O traço que, na verdade, ele está representando uma classe do zero ao 9, e do aos Z maiúsculo ao escutar. Da onde que vem essa classe de caracteres? Que vê na tabela Unicode. Eu vou mostrar pra vocês no próximo vídeo [a] tabela Unicode, como é que ela funciona, e essas sequências de caracteres aqui em expressão regular. Então, basicamente, isso aqui consegue pegar sequências de caracteres, que conseguem utilizar sequências de caracteres utilizando o traço. Beleza.

Bom, é isso por esse vídeo. No próximo vídeo [a] gente vai continuar vendo mais algumas coisas sobre expressões regulares. Valeu, um abraço e até.
