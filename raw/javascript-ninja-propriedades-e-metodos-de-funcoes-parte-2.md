# Propriedades e métodos de funções, parte 2: argumentos no call, null como this e apply

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk. Nós estamos falando sobre funções, métodos e propriedades de funções.

## Argumentos no call

Bom, falamos sobre o call: o call, você consegue passar um this para essa função. Sobre o call, ele tem uma coisa legal também: além de você conseguir passar o this, você também consegue passar argumentos para a função. Então, da mesma forma que você chamaria uma função normal, quando você invoca a função e passa para ela os argumentos que ela precisa, com o call você também consegue fazer, com a diferença de que o primeiro parâmetro vai ser o this, e os outros parâmetros vão ser os outros argumentos que a função pede. Vamos ver na prática isso.

Então, por exemplo, eu estava mostrando a função myFunction. Ela recebe quatro parâmetros, a, b, c e d, e que eu estou dando um console.log no this. Se nem eu não criei esse this, não chamei esse this em lugar nenhum. Logo, se eu invocar essa função sozinha, ele vai retornar: não existe a propriedade lastName, undefined, porque o this aqui está representando a minha frente.

Eu criei dois objetos que têm a propriedade lastName, e aqui no fundo, aqui no final, invoquei a função myFunction utilizando aquele método, o call, passando como this o objeto aqui. Então eu passei o objeto, o primeiro objeto, e ele fez com que o this se transformasse no primeiro objeto. Logo, ele pegou a propriedade lastName desse cara. Depois eu passei o objeto 2, e o this se transformou nesse cara, que o this agora é uma referência ao objeto 2, e o lastName então vai ser o nome do objeto 2.

Só que como eu faço para passar o restante dos parâmetros? Então eu posso passar normalmente. Você posso passar ao lado a, b, c e d, ou quantos parâmetros forem necessários, e eu passar pra minha função. Então, se eu quiser visualizar aquilo, posso colocar o a, b, c, d. Passei aqui só para mostrar no console, para mostrar o lastName. Depois eu mostrar os parâmetros a, b, c e d, só para a gente poder visualizar isso aqui funcionando.

Então, lembrando que o primeiro parâmetro é sempre o this quando você usa o call. O primeiro parâmetro, quem [é] o this da função, e os outros parâmetros são os outros, os parâmetros mesmo daquela função.

E olha só, chamando aquilo: eu tenho o lastName, bem, que é o Silva. Depois eu tenho a, b, c e d, que são os parâmetros que eu passei aqui para essa minha função. Se eu quiser, eu posso passar números, posso passar o que eu quiser, que... como a, b, c e d. Posso passar só de tênis para mim; se eu preciso passar todos, exatamente como invocação de uma função, com a diferença de que você está utilizando o método call. Você é o fato de utilizar a chamada da função que eu faria. Faria dessa forma, que buscaria a função e passaria os parâmetros aqui, que ele iria pegar. Para ele, isso aqui é o d, vai ser undefined, que eu não tô passando nada pra ele. Aí ele disse que não consegue ler nem máquina de cinema, que não existe. Aí eu utilizo o call, que vai passar o objeto aqui que vai ser o meu this, e vai conseguir mostrar o lastName pra mim.

Então basicamente é pra isso que você vai utilizar. A gente vai ver alguns usos interessantes do call, que a gente vai utilizar ele, e qual o sentido de utilizar. Um uso bem bacana aí: imagine o seguinte, você vai fazer a invocação de uma função, e digamos que você queira fazer passar esses parâmetros daqui, 1, 2, 3. Você quer passar de forma dinâmica.

## null como this

Ou melhor, antes de mostrar isso, eu vou mostrar uma outra coisa: que quando você não quer passar this, você pode passar null, porque ele vai trazer o null. Se você não precisar do this, imagine que você não tem um this aqui, às vezes você não vai precisar, você pode passar com o null, ou você pode passar como objeto vazio, qualquer coisa que poderia ser um objeto. O null, na verdade, não é o objeto, mas ele representa o objeto por causa de um bug, como a gente já viu. Mas você pode passar quando você não precisar do null.

E quando você passar o null aqui, o this vai ser null lá no teu método, ou quando você tiver chamando o pra precisar passar null, passo em que o próprio, a própria função para seu this, está? Então a própria função vai sendo this, disse, isso não vai ter mudança nenhuma. Você vai passar o null se você passar para a função. Mas é interessante quando você fechar mal o call [e] você não precisar passar um this específico: você utiliza a própria função como this, você, que é bem interessante.

## Passando um array de argumentos

Uma outra coisa que a gente pode fazer também, imagina lá: eu tinha que os meus quatro parâmetros. Quarto, eu quero aqui passar o lastName, que nem eu quero pegar. Então o name do meu objeto, que é o this dessa minha função, e quero pegar os próximos quatro parâmetros que também que foram passados, e quero mostrar aqui. Só que eu quero fazer isso de uma forma dinâmica. Então digamos, imagina que eu vou fazer... Eu quero fazer um, vou fazer um for, eu quero passar esses parâmetros aqui de forma dinâmica. Ou imagina que esse... eu tenho aqui um array, por exemplo, porque eu tenho um array de argumentos, e esse é um dos meus argumentos: 1, 2, 3.

O que acontece? Digamos que eu quero pegar esse array aqui, que ele veio lá de algum outro lugar qualquer. Como que eu vou quebrar ele para passar parâmetros aqui? Não tem como eu quebrar um parâmetro. O que eu não podia fazer isso aqui: vou chamar como array. Você me chama como array no call, o que vai acontecer?

Olha só: aí ele vai dizer que o primeiro parâmetro, aqui onde eu falei que deixou passar o objeto dois aqui, que o primeiro parâmetro, então, que eu nem o this, no caso, nem, ele vai passar o lastName. Nem o primeiro parâmetro aqui, que é o a, ele vai passar como o array 1, 2, 3, e os outros três parâmetros, ele vai passar com uma definição da política, que ele vai passar como undefined, porque eu não estou passando aqui o parâmetro b, c, d. Eu precisaria passar. Estou passando um array com a rainha; eu não consigo me apresentar esses parâmetros aqui.

Como que eu faria se eu tivesse, se eu precisasse passar um array, por exemplo, para muita coisa, eu quisesse passar de forma dinâmica, ou eu quisesse criar esse array, um array de argumentos para passar o que quisesse, de alguma forma receber um array e passar? Tem como fazer isso.

## O método apply

Bom, da mesma forma que a gente tem o call, a gente tem um método chamado apply, e ele serve exatamente para isso. Ele vai... A gente consegue usar o apply para invocar a função. A gente utilizou, aplicou um primeiro parâmetro, e representando o this daquela função, e a gente utilizou o apply passando argumentos da mesma forma que o call. Só que a diferença é que, com o apply, eu consigo passar um array, ou um array-like, de argumentos aqui para minha função. É a minha função. Quando eu uso o apply, isso aqui vai ser quebrado: esse array aqui, cada item do array vai ser quebrado em algum momento da minha função.

Então vamos ver como é que isso aqui funciona. Se eu utilizar o apply no lugar do call, olha só o que vai acontecer: ele vai pegar esse array, ele vai quebrar cada item. Isso aqui é passado para cada propriedade dessa que vou passar aqui: 1, 2, 3 e 4, que ele vai passar por lá a, b, c, d. E você vê que funciona da mesma forma que... eu vou colocar [a] chamada do call aqui em cima, vai fazer show do call, passa o objeto, 1, 2, 3, 4. Olha só: ele funciona exatamente como call.

A única diferença é que você consegue utilizar um array no lugar de passar os parâmetros como, como parâmetro de uma função mesmo. Aí você passa vários, vários parâmetros. Você só passa dois: o primeiro vai ser o objeto que vai ser o this, e o segundo vai ser um array de itens, que pode ser qualquer coisa: a, b, c. Aqui pode ser um objeto. Então você consegue passar esses parâmetros aqui para o que consegue passar os parâmetros aqui para toda função, chamando o apply, e ele funciona exatamente igual o call está sendo chamado.

Isso eu chamei aqui sem nada, porque ele vai simplesmente invocar a função para mim; estava em um erro dizendo que não existe. Se eu passar aqui com o this, ele vai trazer para mim o this, e os outros parâmetros ele vai trazer como uma... E eu posso passar de itens que passa no array, em cada item do array vai apresentar um parâmetro aqui na função, portanto. Então olha que bacana.

É isso que a gente consegue utilizar, a gente consegue fazer com as funções em JavaScript. Isso é algo bem bacana, é algo que a gente vai utilizar bastante. Eu vou mostrar pra você isso daqui a pouco, os outros usos interessantes do call e do apply, como vai poder utilizar eles de uma forma que seja de fato útil para o nosso dia a dia, para as nossas utilizações. Beleza? Mas eu vou mostrar isso no próximo vídeo, porque pra isso o tempo já acabou. Um abraço. Até lá.
