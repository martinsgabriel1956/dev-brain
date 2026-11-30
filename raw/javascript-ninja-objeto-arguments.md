# Objeto arguments

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk. E na última noite vi gente conversou um pouquinho sobre this, entendemos um pouco mais como funciona this. Agora eu quero falar de um objeto chamado arguments. O que [é] esse objeto arguments? Por que ele existe? O que é que ele tá fazendo aqui?

## O que é o arguments

Bom, basicamente, o objeto arguments, ele, ele, ele é um objeto, um objeto array-like, como a gente chama, porque ele é parecido com o array. Ele funciona como array, mas ele não é um array. E ele aparece implicitamente dentro de funções. Ao meu ver na prática como é que funciona isso.

Eu tenho uma formação aqui, que é minha IIFE. Vou criar aqui uma função myFunction e vou retornar aqui o arguments. Que esse arguments eu não me declarei em lugar nenhum. Esse arguments não existe em lugar nenhum. Colocar um myFunction aqui. Olha que eu chamar. Olha só: ele retornou para a gente um array vazio, ou basicamente o sinal de, de, de conflitos ali vazio.

Acontece dentro de cada função: o arguments representa todos os argumentos passados para a função. De todos os argumentos passados para a função, ficar dentro desse cara. Se você não passar nada aqui, exemplo, você colocar aqui um, por exemplo, e retornar a esse cara, se você achar uma função aqui no console.log e não passa nenhum argumento, isso aqui retorna. André falei correto, retornando undefined, porque eu não estou passando nada. Se eu passar, por exemplo, número um, eu mando então não argumentou. Ele vai trazer para a gente o valor, está? Da mesma forma, se eu passar lá de dois aqui, e eu sei que ele tem, então, dois, ele vai retornando e falei, porque eu não passei o argumento dois. Agora, se eu passar aqui como número dois, como o segundo argumento, ele vai então olhar para 22.

Então isso a gente já viu e aprendeu: que como a gente faz pra passar argumentos para funções. Que a gente tem um objeto implícito dentro de argumentos, chamado arguments. Porque ele pode retornar ele aqui, e ele vai retornar esses dois caras pra gente. Olha só, a Liga Etólia como se fosse um array. Ele não é uma receita. E aí [a] gente vai ver mais pra frente por que ele não é o array. Não vou mostrar agora, eu só queria mostrar que existe esse arguments aqui.

## Acesso por índice

E a gente consegue acessar ele da mesma, na mesma pegada de array. Eu quero retornar arguments, então: arguments e o índice zero. Ele vai retornar só o primeiro argumento. Se eu quiser, não preciso nem passar aqui nenhum argumento. Olha só, ele vai retornar do mesmo jeito que era. Então o segundo, o segundo parâmetro aqui, que é um parâmetro, dois argumentos. Porque ele é como um array, ele começa em um índice zero, e se torna o segundo argumento. E olha só, retornou aqui o número dois. O me agora o terceiro argumento, eu não tenho interesse argumentando que um retorno você não defende.

Então, basicamente, isso que eu queria mostrar: o arguments é esse objeto que ele vai tornar esses caras, que a gente vai falar mais sobre ele, vamos ver vantagens de utilizar ele, como utilizar ele melhor, está, mais para frente. Por enquanto é só pra você sentir um gostinho, em ver que tem esse cara.

## Não nomeie um parâmetro como arguments

E um outro aviso também: nunca nomeie o seu argumento aqui como arguments, porque senão, eu já vi, esse argumento vai virar local e vai acabar sobrescrevendo o arguments mesmo, que ele aparece implicitamente na função. Se você disser que esse é, esse parâmetro aqui chamado arguments, ele vai retornar só o número um pra você. Olha só, porque ele escreve o arguments do JavaScript. Ele vai usar o teu argumento que você criou aqui e vai pegar. Só que se você tentar chamar, pra tentar pegar o número dois e torná-lo dois, ele vai dizer que é undefined. Porque esse cara não é um array, porque você escreveu ele.

Então nunca utilize o nome arguments, ou qualquer nome explícito de JavaScript. Puxou a minha função de fantoche. Você não pode fazer isso aqui. Acho que vai gerar um erro. Sempre procure utilizar um nome diferente, foco mais na frente, de qualquer coisa, na frente, antes ou depois. Mas não utiliza os mesmos nomes de métodos e propriedades do JS. E o arguments, se é que você não deve utilizar dessa forma.

Você vai utilizar ele que dentro da função. Ele aparece sempre dentro de funções. Então, basicamente, ele vai representar todos os argumentos passados. E passar mais coisas aqui: todos os argumentos que eu passar aqui, muitos, vai retornar para a gente, tirar o array e tornar seus argumentos. Olha só, ele retorna para todos aqueles caras. Então, basicamente, é isso.

O desafio da semana aqui já está lançado. Era isso que eu gostaria de mostrar para vocês essa semana. Se você tiver alguma dúvida, alguma dificuldade em resolver o desafio, já sabe: mandei um email para mim, abro uma roda de comentários sobre uma enquete, que eu vou ajudar você a resolver seu problema. Qualquer dúvida, entre em contato comigo, que eu vou dizer você. Beleza? Era isso por hoje. Então até semana que vem, um grande abraço e até lá.
