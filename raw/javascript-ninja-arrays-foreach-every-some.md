# JavaScript Ninja: arrays (forEach, every e some)

Olá. Voltamos com um curso JavaScript Ninja. Eu sou o Fernando Daciuk, que agora vai falar sobre o novo método do array chamado forEach.

## forEach

Para que serve o método forEach? Bom, mas não foi. Basicamente, ele é o método de ler como se fosse uma estrutura de repetição. Ele funciona mais ou menos como a estrutura de repetição for, só que ele funciona de uma forma mais elegante. Ele funciona de uma forma mais funcional. Ver como é que é isso na prática.

Vou criar um array aqui, um array com os itens 1, 2, 3, 4, 5, 6, 7, 8. Eu vou criar um fã de array.forEach, e vou mostrar como é que funciona o forEach. Então, basicamente, ele recebe um parâmetro, que é uma função, e essa função que ele recebe por parâmetro é que vai ter aplicado [a] cada item do array. Então, basicamente, que se eu der um console.log...

Essa função também recebe três parâmetros. Posso usar três parâmetros aqui para ela. O primeiro parâmetro é o item do array. O segundo parâmetro é o índice do item do array, e o terceiro parâmetro é o próprio array. Então, por exemplo, se ele é um console.log, que o item, index e array. Eu chamar que meu código. Então, o primeiro, o primeiro parâmetro é o item. Então, o número 1, e o índice dele, que é o 0, e o terceiro, o parâmetro array. Segundo, o 2. O terceiro, 13, e índice 2; o 4, índice 3; 5, índice 4.

Então era só muito mais elegante do que você utilizar o que. Você pegou um for, i igual a zero, e menor que array.length, é mais, muito mais elegante do que você utilizar essa forma, que você é chamada o console.log para mostrar o console.log, o item do array Warren, e o índice do array ali, e o array, eu, o próprio array. Olha só. Como fica o teu código, conforme só. Como ficou, foi muito mais elegante, que você passe uma função aqui que você pode reutilizar de alguma forma em algum outro lugar.

Então, muito mais, muito mais elegante você utilizar o forEach do que utilizar o que. Eles fazem basicamente a mesma coisa. O te levar um pouco mais rápido que o forEach. Se você for testar a questão de velocidade, em questão de performance, o for, ele é mais rápido que o forEach, está, nos navegadores, e você vai... A gente vai ver mais para frente isso, como testar essa velocidade. Também está previsto ficar com o carro mais rápido.

E, por ele ser um método, você consegue utilizar uma estrutura funcional com ele, consegue fazer algumas coisas legais que nós só conseguimos fazer com funções, que nós não conseguimos fazer com o for. Nesse caso, eles estão só fazendo, com o for, que a mesma coisa, mas com o forEach ele se torna muito mais elegante de escrever e de se fazer a leitura dele.

Então, basicamente, é isso que faz o método forEach. Do tipo que eu vou utilizar o método forEach basicamente para substituir o for. Ele vai fazer aquele mesmo valor do for.

Digamos que você não precise, que você não quer saber o índice, aí você não precisa passar. Você passou o item, não sei o que você quer, o que você pode passar aqui também. Então você só passa os parâmetros que você realmente vai utilizar. Você vai utilizar só o item, você pode utilizar esse parâmetro, que não vai ter nenhum... JavaScript simplesmente vai simplesmente ignorar os outros parâmetros, para, vai fazer nada com eles. Beleza.

Vai mostrar aqui todos os itens do array. Tínhamos algo que era somar todos os itens do array aqui. Então, vou criar uma variável chamada [sum]. Ela vai receber zero por padrão. Aqui eu vou fazer o sum receber tudo o que ele tem mais o item. No final, vou dar um console.log noção, para ver qual a soma de todos os itens. Deixarei soma: 28. Olha só, muito mais elegante de você escrever, muito mais bonito pra você fazer a leitura. Beleza. Então, mais um método aí pra gente, que a gente aprendeu aqui do JavaScript.

## every

Beleza. Pra sua mente, é o que eu quero é mostrar pra vocês, é um método muito bom. Basicamente, o método every faz o quê? Ele é, digamos assim, ele é um predicado do array. Então ele vai aplicar uma função, e essa função... O retorno dessa função vai ser baseado no parâmetro, ou no item do array. Ele vai retornar true [ou] falso. O método every, ele vai retornar, ele vai entender sempre true [ou] falso pra você, tá, sempre true [ou] falso, e ele vai retornar baseado no retorno da função que você passar para o parâmetro pra ele. Na prática fica mais fácil de explicar.

Digamos, aqui eu tenho o meu array, né. Ele mesmo array tinha 1, 2, 3, 4, 5, 6, 7, e agora vai aplicar nele a função que eu vou fazer. Vou colocar aqui... vou passar por uma variável igual a array.[every]. Vou passar uma função aqui. Ele acha essa função que você passa como parâmetro, every, recebe um parâmetro, que é o item do array, e ele vai retornar um valor. Por exemplo, se o item, por exemplo, for menor que 5. Então, ele vai fazer: todos os itens do array forem menores do que 5, ele vai retornar. No final, ele vai retornar falso.

Então, vão ver aqui o console.log, e ele retorna falso pra gente, porque nem todos os itens do array são menores do que 5. Dou um console.log aqui dentro só para você poder visualizar os itens. Acreditar que ele está chamando um, dois, três, quatro, cinco. Aí ele já achou o 6, o 7, e não são menores do que 5. Então, como ele testa por todos, como se viu, pelo menos um item for falso, ele já vai retornar falso, para retornar todos os itens que tem no centro.

Então, por exemplo, se eu disser que o item, itens são menores que 8, por exemplo, que o é que 8, então ele vai retornar true, porque todos os itens do array são.

Então, basicamente, por que você vai usar o método every? Porque você vai usar para testar itens do array, se você quiser testar eles por algum tipo de valor, para verificar se todos eles são indivisíveis. 2, para verificar se todos eles são humanos do que algum número, está, para fazer qualquer tipo de verificação que você precisa que todos os itens do array sejam válidos, ou seja, outro, baseado naquela verificação. Se todos os itens forem true, ele vai retornar true pra você. Ok, ele vai retornar falso.

## some

É outro método que eu queria mostrar: o método que ele faz basicamente o que o método [every] faz. Só que ele faz para alguns elementos. Ou seja, se pelo menos um elemento do array for true, ele vai retornar no estado; senão, ele vai retornar falso.

Então, como é que funciona o método? São uma variável chamada, vou passar o meu array. São uma fantochada que ela recebe também o item, beleza, e o retorno dela vai ser se o item pode ser dividido por 2, 0, está. console.log são.

Se pelo menos um desses itens dividido por dois for igual a zero, ele já vai retornar pra gente. Olha só, se você for olhar, o mundo visível não é divisível por 2, não é igual a zero. O resto é dividido por dois, não é igual a zero, mas o 2 é. Como você precisa testar pelo menos um deles.

Então, basicamente, essa é a diferença entre o some e o every. Ele vai testar por todos os itens: todos os itens tem que ser true. E o some, pelo menos um item tem que ser true, se um item for, ele vai retornar pra você. E o every, todos os itens tem que ser baseado nessa condição aqui que eu estou fazendo aqui dentro. Basicamente, essa é a diferença entre o some e o every.

Então era esse, era esses três métodos. Basicamente, eu queria mostrar para vocês nesse momento. Depois, no próximo vídeo, nós vamos ver mais alguns métodos, beleza? Até o próximo vídeo.
