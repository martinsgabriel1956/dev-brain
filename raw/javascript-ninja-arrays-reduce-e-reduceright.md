# JavaScript Ninja: arrays (reduce e reduceRight)

Olá, voltamos com um curso JavaScript Ninja. Eu sou o Fernando Daciuk, que posso fazer a revisão do desafio da semana 13 e voltar a conversar um pouco mais sobre o array. Ele tem alguns métodos de array que precisa ver, que agora vai conversar um pouco sobre método reduce. Que faz o método? Bom, como o nome já diz, basicamente o que ele faz é reduzir o array.

## reduce

Mas como assim? É bom ver na prática isso. Eu tenho aqui um arquivo onde eu vou fazer os testes aqui. Eu vou criar um array. Esse meu array, vou fazer um aqui com números.

O array não precisa especificamente ser cujo número está no no. Na resolução do desafio, na revisão do desafio da semana passada, nos últimos vídeos, onde acabei de ver que a gente consegue usar esses métodos de array também com objetos dentro do array. Ele precisa... O objeto principal pertenceu ao array, no caso, array. Mas aqui dentro os itens não precisam ser números: podem ser funções, podem ser objetos, podem ser várias coisas.

Vou mostrar com números agora para mostrar o conceito do método. Só que depois [a] gente vai trabalhar com outros tipos dentro do array também, pra gente ver que esse é o quão poderoso são esses métodos. Por enquanto está trabalhando só com números para facilitar a exemplo, fixação do negócio. Mas depois a gente vai mostrar como trabalhar também com objetos dentro deles, como trabalhar com, fazer alguns testes com funções. A gente vai ver outras formas de se trabalhar além dos números.

Então vamos lá. Eu tenho aqui o meu array. Eu vou fazer um reduce. Então, basicamente, o método é ele também. Ele também não modifica o array principal. Na verdade, ninguém ali, diferente dos outros métodos que a gente viu, e do map e do filter, eles não retornam o array com Kate também, né. Eles não retornam array. Eles, na verdade, retornam um número, reduzindo o valor e reduzindo todos esses itens do array [a] um único item.

Então, no nosso caso, o que a gente pode fazer? A gente vai querer uma função de redução. Então, basicamente, ele recebe dois parâmetros: uma função de redução e um segundo parâmetro, que pode ser um valor inicial da redução. E a diferença básica maior é entre o filtro e o map, e que os primeiros parâmetros, na verdade, que ele recebe, o X e Y, que são os primeiros parâmetros, na verdade são o primeiro parâmetro aqui, o X. Na verdade, ele, ele é todo o valor acumulado. Vou colocar aqui como acumulado só para você entender.

Ele recebe todo o valor acumulado, e o Y ele vai receber o valor atual, e depois vai ter o índice e o próprio, e o próprio array. Está muito... aqui nos outros métodos tinha um valor atual, o índice, array. O atual, o item, é o índice daquela função. Array, nesse método reduce, a gente tem primeiro o valor acumulado, que é esse valor acumulado.

Por exemplo, vou fazer um retorno aqui, uma expressão que vai retornar o acumulado mais o valor atual. O que vai acontecer aqui é um console.log do reduce, que é a minha variável aqui. Olha só o valor que vai devolver: olha só, no valor 15, porque ele devolveu o valor do 6. Afinal, quando ele passa por cada item do array, ele vai fazer essa expressão aqui, porque cada item do array sendo usado nos itens do array ou não.

Então, nesse caso, o que acontece? Basicamente, que você vai fazer: vai pegar todo o valor que já está acumulado e somar com o valor atual. Então, basicamente, o que é isso? O valor acumulado é todo um valor que já tem. Como a primeira vez que entra nessa, nesse método aqui, não existe valor acumulado, porque não tem nenhum valor se somado ainda, ele usa isso: pode passar um segundo parâmetro redução, que vai ser o primeiro item. No caso aqui, vai ser o valor acumulado; pode dizer que o valor acumulado zero, é, a partir daqui ele vai somar com o valor atual.

Então, o que acontece é que, basicamente, ele vai fazer, na primeira entrada, na primeira entrada lá, ele vai fazer um comentário aqui para não quebrar o nosso código. Então, na primeira entrada, o que acontece? Ele vai pegar o zero, que é o valor acumulado que a gente passou aqui, que é o primeiro, o primeiro valor, mais o valor atual, que é 1. Isso vai dar um.

Na segunda entrada, quando ele pega o segundo item do array, ele vai pegar o valor acumulado, que agora é 1, e ele vai somar com o próximo do array, que é o 2, e o 2. Isso vai dar 3.

Depois, da terceira entrada que ele vai fazer, ele vai pegar o valor acumulado, 3, e vai somar com o próximo item, que é 3. Então 3 2 3 6.

Na quarta entrada, que a próxima entrada, que é esse item aqui. Lembrando que ele passa por todos os itens da realidade, então a primeira entrada, de segunda, terceira e a quarta entrada: ele pega o valor acumulado de 6, soma com a quarta entrada. Isso vai dar 10.

Está na 5ª entrada, ou seja, no último item aqui, quando ele vai entrar pela última vez, ele vai pegar o valor acumulado de 10 e vai somar com o último item, que é 5. Isso vai retornar pra gente 15, e é esse valor que o retorno está aí. Então você pode ver que é bastante simples assim o que ele faz com os números. Aqui, no caso, mandou ele somar todo o valor que ele tinha acumulado com o valor atual.

Aí, se eu não passar esse valor aqui, o que acontece? Se você não passar esse valor aqui, ele basicamente utiliza o primeiro item e o segundo item aqui nesses valores: o valor acumulado vira o primeiro item, e o valor atual, o segundo item. Está aí, ele vai fazer a expressão acumulado mais atual, que é um mais dois, mais dois é igual a 3. Ele vai entrar aqui e ele já parte para o próximo. Então o índice, isso acaba se tornando mais um, porque o atual e o índice zero, o acumulado do índice zero, atual.

Então ele entra aqui uma vez, e se eu não passar ele vai retornar para o mesmo valor, o mesmo valor de 15. E quem precisar passar um valor, que não é obrigatório passar o valor. Mas em alguns momentos você vai precisar; em alguns momentos pode ser necessário você passar o valor ele. Então pode ser interessante você utilizar essa fórmula.

## reduce com strings

Eu consigo utilizar com outras coisas, por exemplo. Consigo usar, por exemplo, com esses, consigo. Digamos que eu vou colocar o meu nome lá. F, R... D.

Então, que acontece? De colocar uma string aqui, né, array. Isso. Nem sabe que isso é somado com isso, ele faz o quê? Concatena. O que vai acontecer nesse caso? Então ele vai pegar cada item e vai concatenar um com o outro. Certo? Quando ele faz uma concatenação de string, isso, né. Ou quando ele soma isso, ele vai concatenar um no outro e vai trazer o meu nome completo aqui.

A ideia é que o reduce traga meu nome completo. Executando aqui, eu não sei o que acontece: ele simplesmente reduz para 23 o nosso nome completo. Basicamente, o que o idiota vai fazer. Mas o idiota, como a gente já viu, ele simplesmente vai reduzir esse método e D converter pra esse timinho, no caso disso. Ele funciona exatamente do mesmo jeito. Ele faz o reduce dos nossos valores. Só que você usa com o idiota aqui. Só que se ele utilizar números, por exemplo, ele vai também juntar os números: é simplesmente concatenar os números e converter para isso, tem de concatenar os números. Ele não vai somar.

Então, no caso, [a] gente pode usar o reduce para fazer essa redução, diz: array, caro, todos os itens do array, quero fazer alguma coisa com eles.

Basicamente, o every e o some, eles fazem praticamente a mesma coisa que o reduce, mas a diferença é que eles retornam true ou false, e pode ser que eles não passem por todos os itens do array. O reduce vai passar sempre por todos os itens do array, fazendo a expressão que você mandar aqui. No caso, ele está mandando simplesmente somar, pois pode fazer qualquer coisa. Está, mais pra frente a gente vai ver outros exemplos, para entender melhor como funciona isso.

## reduceRight

Beleza. Além de 230 mil, reduceRight, que faz reduceRight, e reduceRight, que vai fazer basicamente o mesmo esquema que o reduce. Só que com a diferença de que o reduceRight, ele vai fazer da direita para a esquerda. Então, por exemplo, se usar reduceRight, ele vai começar a reduzir, né. Ele vai fazer a redução do meu array, só que da direita para a esquerda.

Então eu só troquei o reduce [pelo] reduceRight. É tudo igual: o valor acumulado, o valor atual, o índice e o array, e o array completo aqui. Vou fazer a mesma coisa: vou pegar o valor acumulado e vou passar para tão alto. Valor acumulado vai ser um zero, e o atual vai ser o D, se eu não tiver passado nenhum, nenhum parâmetro aqui no segundo parâmetro do reduceRight. Pegar 1 0 d.

Então, basicamente, ele vai mostrar o meu nome invertido aqui quando eu executar a minha função. Era só eu, quando executasse esse cara aqui, ele vai simplesmente fazer a redução ao contrário. É basicamente o mesmo esquema que te viu com o array, o Metro do RJ.

Isso porque quem está utilizando isso, ele usa: se a gente estiver utilizando números, ele vai simplesmente fazer os cálculos também é ao contrário. Se usar 1, 2, 3, 4, por exemplo, executar aqui, ele vai fazer a soma normal: simplesmente ele está somando aqui. Ele faria diferença, por exemplo, se usasse exponenciação ou qualquer coisa do tipo.

Então, nesse caso aqui, como estou só somando, estamos somando da direita para a esquerda quanto da esquerda para a direita, não vai fazer diferença nenhuma. Basicamente, é isso que vai, que acontece.

Então esses são uns dois métodos que eu queria mostrar. Agora, no próximo vídeo, te vai ver mais alguns métodos do objeto array. Beleza? Até então.
