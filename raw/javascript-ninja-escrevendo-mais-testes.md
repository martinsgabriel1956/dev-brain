# Escrevendo mais testes

Olá, voltamos com um curso JavaScript Ninja, o meu nome é Fernando Daciuk. Que é bom: no último vídeo, nós estávamos quando estão testando, no entanto, não estão testando o nosso módulo de soma. A gente parou um teste aqui, porque o teste quebrou quando a gente tentou fazer uma soma de dois valores que não são o número: 2, duas strings, no caso, um ou dois valores diferentes de número, que eles foram concatenar. E eles deveriam retornar um erro.

## Green: testando o tipo com typeof

Então agora a gente vai fazer essa implementação. A gente fez, então, um teste, e a parte vermelha do teste, né, o Red. Agora ele vai fazer o Green, com um mínimo de implementação possível, testando as duas entradas, que elas têm que ser exatamente iguais ao número. Mas quem vai fazer isso?

Então, se um dos números não foi passado, ele vai retornar um erro. Se o número um for diferente... não, posso usar o `typeof`. Ele for diferente, não, ou o número dois for diferente, também não, ou o número dois for diferente. Então ele vai retornar também o erro, e esse erro vai dizer que os parâmetros devem ser números.

Agora vamos executar o Mocha, vamos ver se é que funciona. E ainda quebrou, dizendo que não se nota falha. Obviamente, porque eu passei na tecla todo, mas ele tem que comparar com isso. Eu não tenho nenhuma variável chamada [assim]; por isso ele deu um erro dizendo que não está definido. Obviamente, porque o `typeof` retorna... ele testa por meio da frente.

Que ele vai fazer: Mocha. Vamos testar de novo. Ele passou e disse que Gay is not found, porque eu usei, em vez de... eu, erro em inglês. E agora, mais uma vez executando Mocha: beleza, passaram. Agora nós temos cinco testes para o nosso módulo de soma.

## Refactor: isEmpty e isNumber

Agora ele vai ver se a gente precisa fazer algum refactor. Dá para refatorar alguma coisa aqui? Dá, né. Como que vai refatorar? A gente pode criar alguns outros métodos. Por exemplo, eu posso criar uma função aqui é pra fazer essa validação do if, `num1` e `num2`. Eu posso criar um incidente: eu passasse o site e retornar se o argumento for em branco. Ou seja, eu queria criar o método `isEmpty` para poder verificar se isso é invertido, ou `isEmpty(num2)`. Então, se o número 1 tiver em branco na frente, ou o número 2 tiver em branco, então ele vai retornar àquele.

Vamos ver se os nossos testes devem continuar passando. Lembrando que, [no] refactor, você deve fazer... você também refatora, altera o código. Agora é o momento de você escrever código limpo. Você quebrou o código de forma correta, de forma legível. Mas você não deve escrever nenhuma implementação nova. Tais implementações devem continuar as mesmas. Os testes que passam devem continuar passando. Não deve ter nenhum teste... lembrando que, na hora que você vai fazer um refactor, então, você tiver fazendo refactor, você não deve quebrar nenhum teste. Os testes devem continuar passando.

Outro refactor que a gente pode fazer aqui é verificar a tipagem para verificar se o número. Pode criar aquilo que não... vou passar o argumento aqui, retornar se o argumento [é] número. Como a gente pode testar seu número? Lembro que a gente tinha um método de objetos, que é o `toString`, que ele testa pelo retorno do objeto e verifica a string retornada. Ele traz exatamente o tipo de objeto. A gente viu, e, algumas aulas atrás. E é isso que a gente vai usar, porque ele não é tão seguro se a gente utilizar, por exemplo, o `typeof`.

## new Number e o typeof

Imagine, então, que eu vou criar um número lá utilizando o `new Number` e passando o número ali. Quando eu utilizo `new Number`, aquilo que vai acontecer, na verdade, ele vai pegar o parâmetro passado e vai gerar um novo objeto do tipo `Number`. Só cresceu testagem de, é pior do que, o que vai acontecer? Ele vai quebrar os meus testes. Por que? Porque, na verdade, esse meu parâmetro, usando o `new`, ele, ele, ele transforma o meu, o meu número, do meu número, no caso, é um novo objeto. Então ele já não é mais um número puro, ele é um objeto. Quando você utiliza o `new Number`, se você utiliza o `typeof`, [ele] não consegue diferenciar o `Number` de um objeto. Ele vai dizer que isso aqui, na verdade, ele é um objeto, em vez de seu número.

Por isso, vai, então, ao invés de utilizar o `typeof`... de voltar como estava aqui, o Mocha: beleza, passou os nossos testes. Ao invés de utilizar o `typeof`, a gente vai criar uma função aqui, `isNumber`, recebendo o argumento e utilizando o `Object.prototype.toString.call`, passando o argumento como parâmetro, e verificar se ele é igual a isso: `'[object Number]'`.

Isso aqui vai retornar um número independente se o nosso número for um número mesmo, ou se ele for um número criado a partir do objeto `Number`. Então vamos ver se isso aqui funciona. Então, se o número 1 for número, ou not `isNumber`, o número 2 também, not `isNumber(num2)`, o que vai acontecer? Ele vai, então, entrar nessa função. Essa verificação não vai verificar se ele é um número, e, se não for o número, ele vai retornar um erro.

Lá, mudar novamente o Mocha, e beleza: nossos testes passaram. Está tudo funcionando bonitinho. Se ele utilizar `new` aqui, por exemplo, pode ver que ele não quebra. Por que? Porque ele sabe que, ainda que você utilize `new`, ele transforma aquele cara no objeto, ele vai ser um número, ele vai poder ser utilizado como um número.

## isNaN

Uma ou outra função que a gente pode usar também, que ainda não viu, é uma função que eu acho que eu acabei nem mostrando pra vocês. É uma função [`isNaN`], que significa que você verifica se o número é um not a number. Isso aqui você pode utilizar também no lugar de fazer a verificação [de] não [ser] o número. [`isNaN`], isso [a] gente verifica pra ver se ele não é. Se ele é um `NaN`, acha que isso aqui ele vai ser falso. Se eu passar, por exemplo, o nove mesmo, aí ele vai ser `NaN`... em que ele vai quebrar.

Então, por isso [é] interessante utilizar o próprio `isNumber`, ao invés de utilizar o `isNaN`, a função que criou aqui. Então, se ele não for o número, não for `isNumber`, se o número 2 também não for número, ele vai retornar um erro. Se não, ele vai retornar a soma desses dois caras.

## Quando parar de escrever testes

Feito isso, o nosso módulo passou, nos nossos testes passaram. Temos cinco testes passados, e assim fez a implementação de um módulo de soma.

Agora, se me perguntar: quantos testes mais eu preciso escrever? O que mais eu preciso fazer para melhorar o meu código? Quanto mais eu preciso fazer? Aí você tem que dizer: basicamente, o que eu precisava era de um módulo que fizesse a soma de dois números, e que retornasse [erro] se esses caras não fossem um número, ou se esses caras tivessem [em] branco. Essa validação que eu estou fazendo... eu fiz algumas, eu fiz algumas, algumas, algumas, exceto algumas melhorias, para testar e garantir que aquilo que a gente está fazendo, o teste que ele está fazendo, ele realmente é um teste funcional, é algo que está... ou melhor, esses refactors que foram feitos foram feitos para melhorar o nosso código, para que o nosso código, ele fique escrito de uma maneira muito mais legível, né.

Então, assim: quando é que você tem que refatorar? Quando é que você tem que continuar escrevendo o: "Eu preciso escrever mais esse teste aqui?" Quando eu preciso continuar escrevendo o teste? Se eu tiver mais alguma coisa para testar. Por exemplo, se eu quiser fazer mais alguma validação do meu código, eu preciso escrever mais algum teste para testar essa validação.

Exemplo: imagine que toda função de soma só pode somar números que sejam entre 10 e 20, ou números entre 1 e 100, por exemplo. Porque os nossos testes aqui, viu que a gente vai utilizar sempre valores válidos dentro daquilo que é permitido no nosso módulo. Então a gente fez um módulo de soma que somaria dois números quaisquer. Agora, se eu quiser dizer que o nosso módulo de soma, ele vai simplesmente testar números que vão fazer a soma de 1 a 10, por exemplo, esses testes aqui que já existem não vão quebrar? Se eu precisar remover algum teste que não vai funcionar porque eu modifiquei o meu módulo, porque eu modifiquei meu módulo, então eu removo meu teste, porque o teste, ele deve refletir exatamente aquilo que o módulo faz.

O nosso, o nosso módulo, ele faz exatamente isso. Ele faz só uma... verifica se está retornando o erro quando passa só um parâmetro, está retornando, eu sei, se eu passo algum parâmetro que o meu número. Então ele está fazendo todas essas verificações. Eu tenho vários asserts aqui para garantir que o meu código está funcionando corretamente.

## Testes como documentação

Um dos motivos [é] de você testar e garantir que tudo vai funcionar. O segundo motivo é: depois de um tempo que você escreve um módulo, você esquece como ele está funcionando. Muitas vezes você esquece, se o teu módulo for grande. Claro, no módulo de soma, como a gente fez aqui, é algo bastante simples, né. É bem possível que você não vai esquecer o que ele faz. Mas, se você ficar muito tempo sem utilizar o módulo seu, você não vai lembrar tudo o que ele faz. E pra lembrar [o] que o módulo está fazendo, para criar uma nova implementação, pra saber o que o módulo já tem ou não, você vai precisar fazer testes manualmente pra ele, lembrando do que ele faz.

Se você olhar aqui os nossos testes, eles servem pra gente como uma documentação. Então, quando você roda os testes, ele passa todos os testes, e ele diz que o módulo de soma deveria ser uma função. Então eu sei que o módulo de soma é uma função. Esse módulo deveria retornar [10] depois que eu passar um [e] 9; o módulo deveria, então, na 5 quando eu passar 2 e 3; o módulo deveria retornar um erro se receber somente um parâmetro; e o módulo deveria, então, [retornar] erro, o meu tio, o que tinha um parâmetro, não foram o número exato.

Então, essa é basicamente uma documentação do meu módulo. Eu sei exatamente as implementações que foram feitas nele. Eu sei que ele é uma função, que ele aceita dois parâmetros, que, se for passado só um parâmetro, ele vai dar um erro, que, se for passado um parâmetro que não é número, ele também vai retornar um erro.

Então, essa é a ideia de você utilizar testes no seu módulo. Essa é a ideia de você utilizar testes no seu projeto. E a ideia de você utilizar TDD é que você vai escrever o mínimo de código possível, ao invés de você utilizar uma quantidade exorbitante de código, ou escrever código para depois testar. Você testa primeiro o que você precisa, e depois você começa a implementar. Então, essa é basicamente a ideia de você escrever testes. Beleza?

A gente vai ver mais alguns exemplos de teste, vou mostrar alguns exemplos pra vocês, mas a premissa básica é essa. Vou mostrar também alguns exemplos de TDD. A gente vai ver, no próximo vídeo, alguns exemplos sobre entender mesmo como, como o TDD [é], antes de utilizar o BDD dessa forma, TI, o BDD. Vou mostrar para vocês também a documentação onde foi tirado o Chai, e onde foi tirado a documentação do módulo com que você pode fazer, com o Mocha. Vamos ver também algumas coisas sobre completude de código, está, no próximo [vídeo]. A gente vai continuar, então. Vamos ver algumas coisas sobre isso. Beleza.
