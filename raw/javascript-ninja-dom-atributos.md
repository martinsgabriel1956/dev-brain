# Percorrer o DOM, atributos: atributos como propriedades, className, getAttribute, parseFloat, parseInt e setAttribute

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que agora é hora de falar sobre atributos de elementos no DOM, tá bom?

## Atributos padrão como propriedades

Basicamente, como a gente pode manipular atributos no DOM? Primeiro, tem uma forma de manipular aqui, são os atributos padrão de HTML, que a gente pode utilizar eles como propriedades dos próprios elementos. Então, por exemplo, se você tiver uma propriedade aí, eu posso utilizar elemento.value. Você lembra, a gente já viu o elemento.value, né? Dos inputs, dos botões, a gente tem uma propriedade, o value, padrão do HTML. Então a gente consegue pegar esses atributos exatamente como propriedades.

Na prática, isso funcionando. Vou remover nosso código tudo aqui, deixar só o main aqui. O que acontece? Vão manipular, então, alguns atributos. Nesse caso, eu tenho aqui o atributo class no main, e tenho o atributo data-js, que não é um atributo padrão do HTML. Ele é um padrão do HTML5, o data-attributes, só que ele não é um atributo padronizado do HTML. Quais são os atributos padronizados? Eu tenho id, colocar aqui o id, só para você poder visualizar o que acontece.

## className

A gente consegue pegar... fazer aqui: console.log. Ponto. Ele deve mostrar o className pra mim, do main, que é... certo? Eu não utilizo a palavra class, porque a palavra-chave class é uma palavra-chave reservado na linguagem JavaScript, que vai ser utilizada em versões... na próxima versão, no caso, do JavaScript. Não é isso que ele está valendo, inclusive essa palavra-chave class já [é] utilizado. Então a gente não pode utilizar ela pra pegar o nome de classe. Então os navegadores implementar, ou [a] especificação, melhor, e implementou como className. E isso vai trazer o nome da classe daquele elemento para [a] gente. Então você pode ver que ele traz mesmo, porque é um nome da classe do elemento do main: está tem a classe [main], e tem o id.

E assim eu consigo pegar qualquer atributo que seja padrão HTML, como o elemento... ou atributo value, ou qualquer atributo que eu quiser pegar. Eu consigo pegar o valor dele dessa forma.

## Getters e setters

Uma outra forma que eu posso utilizar também com os atributos... ele é uma outra coisa que você precisa saber, melhor dizendo: que esses atributos são getters e setters. Então, por exemplo, eu tenho um atributo class, né? Eu posso modificar o atributo className do main. Se eu colocar aqui igual a Rose, por exemplo, ele vai modificar o className do main de mim pra você. Olha só: tive classe almoço, e não tenho mais a classe main, porque ele substituiu a classe. Posso fazer por também, ao invés de main, inevitável. Ou seja, eles são getters e setters. Quando você seta um valor, quando você usa a atribuição, o sinal de igual, ele vira um setter: você está setando um valor pra ele. E quando você não usa o sinal de igual, você só usa o nome dele, ele vira um getter, ou seja, você pega, você obtém o valor dele. E assim você consegue pegar o valor que você... que você precisa ver, certo?

## getAttribute

Então aqui tem um elemento que a gente pode pegar. Só que tem uma outra forma que a gente pode pegar qualquer tipo de atributo, que é o método chamado getAttribute. Então o método é getAttribute, que ele faz o... aqui é um método onde você pode passar o tipo de atributo que você quer, que você faça exatamente o nome do atributo como ele é na tag HTML. Porque é que você passa uma string. Você não vai utilizar uma palavra-chave reservada da linguagem como propriedade. Daí você vai passar uma stringzinha como parâmetro aqui do getAttribute. O que ele vai fazer? Ele vai retornar pra você exatamente aquele parâmetro que você quer.

É assim que a gente faz isso pra pegar, por exemplo, o parâmetro data-js. Aí, aqui, se você quiser pegar, nada acontece. Eu posso utilizar a data para sim, ir getAttribute, data-js. Ele vai trazer pra mim o atributo data-js do elemento main. Você vê que é bem simples de se utilizar.

E lembrando que o getAttribute, ele retorna sempre string. Então, por que isso é importante saber? Por exemplo, se você tiver algum número da data-number, vou colocar lá o número 1 no data-number. 2, você coloca o data-number2, certo? Se você tentar somar aqui, por exemplo, o data-[number] com o data-number2, que ele vai fazer? Ele não vai somar; concatenar os valores, porque ele retorna simplesmente string.

## parseFloat e parseInt

Como você faz para somar? Tem que fazer aquele esquema de converter esse valor para o número, utilizando o sinal de mais, uma das formas. Aí ele vai somar. Utilizando dois métodos que a gente não viu ainda, duas funções que você não viu ainda, mas [a] gente vai ver, talvez, mais pra frente. Coisa interessante você saber: se são parseFloat, que o que faz o parseFloat? Ele converte esse número para um número decimal. No caso, ele converte um número que pode ter casas decimais. Então você converte esse parseFloat e soma. Então, se for um número que tenha casas decimais, parseFloat, ele vai converter aquele número para decimal. Ou seja, se eu tiver casas decimais aqui, por exemplo, o ponto 2, ele vai fazer a soma correta: 3.2. Ele soma corretamente, como se tivesse mesmo casas decimais.

Como posso utilizar o parseInt? O parseInt, passando sempre o segundo parâmetro aqui, 10, que eu vou dizer que é o número decimal. Depois a gente vai ver mais ou menos, mas melhor, assim, como é que ele funciona. Mas só para você saber: o parseInt, você consegue converter um número, que você precisa passar sempre um segundo parâmetro aqui, que é esse o número 10, que vai representar que são números decimais. É assim que você vê que ele vai sempre pra inteiro, o parseInt. Então, se eu tiver o número quebrado aqui, ele vai ignorar o número quebrado e vai se somar somente os inteiros. Só para você saber que é dessa forma que o atributo funciona.

## setAttribute

E você tem também o parâmetro setAttribute, que você pode setar um atributo. Você pode criar um atributo novo, você pode modificar o valor de um atributo. Então você vai fazer o setAttribute. Ele vai funcionar exatamente como aquele que... como quando você atribui um valor para um parâmetro existente. Nesse caso, você pode utilizar também parâmetros que não existem.

Então, por exemplo, parâmetros que não são padrões do HTML, como, por exemplo, apontei aqui o data... acontece. Digamos que ele queira substituir... pegar aqui. Digamos que eu queira substituí-la do main, o atributo data-js. Eu vou colocar o valor dele como main-attribute, setAttribute. Se eu atualizar aqui, você vê... ele me disse. Você vê que o data-js dele mudou pra main-attribute, setAttribute. Se você quiser setar um outro atributo, a data-js2, então ele cria pra você, se não existir esse atributo, que está aqui no final de data-js2, main-attribute. Então, por setAttribute, serve... e serve pra você tanto criar novos atributos e atribuir um valor a eles, ou você modificar um atributo já existente, atribuindo um novo valor. Beleza?

Bom, por essa semana era isso. O desafio da semana 26 já está lançado. Você já está desafiado. Pode lá no 29 baixar o desafio. Já sabe: se tiver alguma dúvida, mandou e-mail pra mim. Abra uma baixando do vídeo, que eu comento no teu post quais. Lembrando de sempre me marcar nos pull requests lá, para que eu possa visualizar o teu post com esta beleza. Bom, era isso para essa semana. Um abraço, e até semana que vem.
